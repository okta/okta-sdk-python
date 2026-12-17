"""Wrap over-long lines in generated SDK files (post-generation step).

OpenAPI Generator writes each spec description as one long string literal,
docstring line or comment. This script rewraps only lines longer than the
limit (default 127, the flake8 limit in .flake8):

* single-line string literals are split into adjacent literals, which Python
  concatenates at compile time, so the value is unchanged;
* long lines inside docstrings and other triple-quoted strings, and long
  full-line comments, are wrapped at spaces.

Before writing a file the script parses it again and checks that its AST is
identical to the original, comparing docstrings with whitespace normalized.
A file that fails the check is left untouched and reported.

Usage (after generate.sh, autoflake, isort and black):

    grep '^okta/.*\\.py$' .openapi-generator/FILES | xargs python openapi/scripts/wrap_long_lines.py

Pass --check to report the files that would change without writing them.
"""

import argparse
import ast
import io
import re
import sys
import textwrap
import tokenize

STRING_RE = re.compile(r"^([rRbBuUfF]*)(['\"])(.*)\2$", re.DOTALL)
MIN_PIECE = 20


def _normalize_docstrings(tree):
    """Collapse whitespace in docstrings so wrapped docstrings compare equal."""
    for node in ast.walk(tree):
        body = getattr(node, "body", None)
        if not isinstance(body, list) or not body:
            continue
        first = body[0]
        if (
            isinstance(first, ast.Expr)
            and isinstance(first.value, ast.Constant)
            and isinstance(first.value.value, str)
        ):
            first.value.value = " ".join(first.value.value.split())
    return ast.dump(tree)


def _string_spans(source):
    """Yield (row, start_col, end_col, depth, is_triple, end_row) for string literals.

    Rows are 1-based. ``depth`` is the bracket depth at the literal.
    f-strings (tokenized as FSTRING_START..FSTRING_END on Python 3.12+) are
    reported as one span.
    """
    depth = 0
    fstring_start = None
    fstring_nesting = 0
    fs_start_tok = getattr(tokenize, "FSTRING_START", None)
    fs_end_tok = getattr(tokenize, "FSTRING_END", None)
    for tok in tokenize.generate_tokens(io.StringIO(source).readline):
        if fs_start_tok is not None and tok.type == fs_start_tok:
            if fstring_nesting == 0:
                fstring_start = tok
            fstring_nesting += 1
            continue
        if fs_end_tok is not None and tok.type == fs_end_tok:
            fstring_nesting -= 1
            if fstring_nesting == 0:
                start = fstring_start
                triple = start.string.endswith(('"""', "'''"))
                yield start.start[0], start.start[1], tok.end[1], depth, triple, tok.end[0]
            continue
        if fstring_nesting:
            continue
        if tok.type == tokenize.OP:
            if tok.string in "([{":
                depth += 1
            elif tok.string in ")]}":
                depth -= 1
        elif tok.type == tokenize.STRING:
            body = tok.string.lstrip("rRbBuUfF")
            triple = body.startswith(('"""', "'''"))
            yield tok.start[0], tok.start[1], tok.end[1], depth, triple, tok.end[0]


def _split_points(content, is_fstring):
    """Indexes just after a space where the literal content may be split."""
    points = []
    brace = 0
    for i, ch in enumerate(content):
        if is_fstring:
            if ch == "{":
                brace += 1
            elif ch == "}":
                brace -= 1
        if ch == " " and brace == 0 and i + 1 < len(content):
            backslashes = len(content[:i]) - len(content[:i].rstrip("\\"))
            if backslashes % 2 == 0:
                points.append(i + 1)
    return points


def _safe_cut(content, cut, is_fstring):
    """True if a literal can be split before index ``cut`` without changing its value."""
    if cut <= 0 or cut >= len(content):
        return False
    # Do not split inside an escape sequence such as \n, \x41, é or \N{...}.
    i = 0
    while i < cut:
        if content[i] != "\\":
            i += 1
            continue
        nxt = content[i + 1] if i + 1 < len(content) else ""
        if nxt == "N" and i + 2 < len(content) and content[i + 2] == "{":
            close = content.find("}", i)
            length = (close - i + 1) if close != -1 else 2
        else:
            length = {"x": 4, "u": 6, "U": 10}.get(nxt, 2)
            if nxt in "01234567" and nxt:
                m = re.match(r"[0-7]{1,3}", content[i + 1:])
                length = 1 + len(m.group())
        if i < cut < i + length:
            return False
        i += length
    if is_fstring:
        # Only cut outside replacement fields and never between doubled braces.
        depth = 0
        i = 0
        while i < cut:
            pair = content[i:i + 2]
            if depth == 0 and pair in ("{{", "}}"):
                if i + 1 == cut:
                    return False
                i += 2
                continue
            if content[i] == "{":
                depth += 1
            elif content[i] == "}":
                depth -= 1
            i += 1
        if depth != 0:
            return False
    return True


def _forced_cut(content, start, limit, is_fstring):
    """Cut point inside a word (for long URLs), preferring after / ( # . - _."""
    end = min(start + limit, len(content) - 1)
    for i in range(end, start + MIN_PIECE // 2, -1):
        if content[i - 1] in "/(#.-_" and _safe_cut(content, i, is_fstring):
            return i
    for i in range(end, start, -1):
        if _safe_cut(content, i, is_fstring):
            return i
    return None


def _chunk(content, is_fstring, first_width, width):
    """Split content so each chunk fits the given widths (in chars).

    Splits at spaces where possible, and inside a word only when a single
    word (usually a URL) is longer than the room left.
    """
    points = _split_points(content, is_fstring)
    chunks = []
    start = 0
    limit = first_width
    while len(content) - start > limit:
        candidates = [p for p in points if start < p and p - start <= limit]
        if candidates and candidates[-1] - start >= min(MIN_PIECE, limit // 2):
            cut = candidates[-1]
        else:
            cut = _forced_cut(content, start, limit, is_fstring) if limit > 0 else None
            if cut is None:
                if not candidates:
                    break
                cut = candidates[-1]
        chunks.append(content[start:cut])
        start = cut
        limit = width
    chunks.append(content[start:])
    return chunks


def _literal(prefix, quote, chunk):
    p = prefix
    if "f" in prefix.lower() and "{" not in chunk and "}" not in chunk:
        p = prefix.replace("f", "").replace("F", "")
    return f"{p}{quote}{chunk}{quote}"


def _wrap_string_line(line, span, max_len):
    """Return replacement lines for a line whose long single-line literal is split."""
    _, start_col, end_col, depth, _, _ = span
    head, text, tail = line[:start_col], line[start_col:end_col], line[end_col:]
    m = STRING_RE.match(text)
    if not m:
        return None
    prefix, quote, content = m.groups()
    is_f = "f" in prefix.lower()
    overhead = len(prefix) + 2
    indent = len(line) - len(line.lstrip())

    if depth > 0 and start_col <= 80:
        cont = " " * start_col
        first_width = max_len - start_col - overhead
        width = first_width
        chunks = _chunk(content, is_f, first_width, width)
        last_room = max_len - start_col - overhead - len(tail)
        if len(chunks[-1]) > last_room:
            chunks = chunks[:-1] + _chunk(chunks[-1], is_f, last_room, last_room)
        if len(chunks) < 2:
            return None
        out = [head + _literal(prefix, quote, chunks[0])]
        out += [cont + _literal(prefix, quote, c) for c in chunks[1:]]
        out[-1] += tail
        return out

    # Wrap the literal in new parentheses on its own lines.
    head = head.rstrip()
    cont = " " * (indent + 4)
    width = max_len - len(cont) - overhead
    chunks = _chunk(content, is_f, width, width)
    out = [head + ("(" if head == "" or head.endswith(("(", "[", "{")) else " (")]
    out += [cont + _literal(prefix, quote, c) for c in chunks]
    out.append(" " * indent + ")" + tail)
    return out


def _wrap_text_line(line, max_len, comment):
    """Wrap a docstring line or full-line comment at spaces."""
    stripped = line.lstrip()
    indent = line[: len(line) - len(stripped)]
    if comment:
        lead = indent + "# "
        text = stripped[1:].lstrip()
    else:
        lead = indent
        text = stripped
    wrapped = textwrap.wrap(
        text,
        width=max_len,
        initial_indent=lead,
        subsequent_indent=lead,
        break_long_words=False,
        break_on_hyphens=False,
    )
    if len(wrapped) < 2:
        return None
    return wrapped


def wrap_source(source, max_len):
    """Return (new_source, unresolved_line_numbers)."""
    lines = source.split("\n")
    long_rows = {i + 1 for i, ln in enumerate(lines) if len(ln) > max_len}
    if not long_rows:
        return source, []

    single = {}
    triple_rows = set()
    for span in _string_spans(source):
        row, start_col, end_col, _, triple, end_row = span
        if triple or row != end_row:
            triple_rows.update(range(row, end_row + 1))
            continue
        if row in long_rows:
            best = single.get(row)
            if best is None or end_col - start_col > best[2] - best[1]:
                single[row] = span
    comment_rows = set()
    for tok in tokenize.generate_tokens(io.StringIO(source).readline):
        if tok.type == tokenize.COMMENT and tok.start[0] in long_rows:
            if lines[tok.start[0] - 1].lstrip().startswith("#"):
                comment_rows.add(tok.start[0])

    comment_on_row = set()
    for tok in tokenize.generate_tokens(io.StringIO(source).readline):
        if tok.type == tokenize.COMMENT:
            comment_on_row.add(tok.start[0])

    unresolved = []
    for row in sorted(long_rows, reverse=True):
        line = lines[row - 1]
        new = None
        if row in single:
            new = _wrap_string_line(line, single[row], max_len)
        elif row in comment_rows:
            new = _wrap_text_line(line, max_len, comment=True)
        elif row in triple_rows:
            new = _wrap_text_line(line, max_len, comment=False)
        elif row not in comment_on_row:
            # Code that is long only because of long generated identifiers
            # (imports, annotations, enum members) cannot be wrapped safely.
            new = [line + "  # noqa: E501"]
        if new is None:
            unresolved.append(row)
            continue
        lines[row - 1:row] = new
    return "\n".join(lines), sorted(unresolved)


def _unresolved(source, max_len):
    """Long lines left over that flake8 would still report (not covered by noqa)."""
    lines = source.split("\n")
    noqa_rows = {i + 1 for i, ln in enumerate(lines) if "# noqa" in ln}
    # flake8 applies a noqa on the last line of a multi-line string to every line of it.
    for row, _, _, _, _, end_row in _string_spans(source):
        if end_row in noqa_rows:
            noqa_rows.update(range(row, end_row + 1))

    def url_only(ln):
        # pycodestyle skips E501 for a line that is a single long word (e.g. a URL).
        chunks = ln.split()
        single = len(chunks) == 1 or (len(chunks) == 2 and chunks[0] == "#")
        return single and len(ln) - len(chunks[-1]) < max_len - 7

    return [
        (i + 1, ln.strip()[:80])
        for i, ln in enumerate(lines)
        if len(ln) > max_len and (i + 1) not in noqa_rows and not url_only(ln)
    ]


def process(path, max_len, check):
    with open(path, encoding="utf-8") as fh:
        source = fh.read()
    new = source
    for _ in range(5):
        updated, _ = wrap_source(new, max_len)
        if updated == new:
            break
        new = updated
    unresolved = _unresolved(new, max_len)
    if new == source:
        return False, unresolved, None
    try:
        same = _normalize_docstrings(ast.parse(source)) == _normalize_docstrings(ast.parse(new))
    except SyntaxError as exc:
        return False, unresolved, f"result does not parse: {exc}"
    if not same:
        return False, unresolved, "AST changed; file left untouched"
    if not check:
        with open(path, "w", encoding="utf-8") as fh:
            fh.write(new)
    return True, unresolved, None


def main(argv=None):
    parser = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    parser.add_argument("files", nargs="+")
    parser.add_argument("--max-line-length", type=int, default=127)
    parser.add_argument("--check", action="store_true", help="report only, do not write")
    args = parser.parse_args(argv)

    changed = 0
    errors = 0
    for path in args.files:
        did_change, unresolved, error = process(path, args.max_line_length, args.check)
        changed += did_change
        if error:
            errors += 1
            print(f"{path}: {error}", file=sys.stderr)
        for row, snippet in unresolved:
            print(f"{path}:{row}: could not wrap: {snippet}", file=sys.stderr)
    verb = "would change" if args.check else "changed"
    print(f"{changed} file(s) {verb}, {errors} error(s)")
    return 1 if errors else 0


if __name__ == "__main__":
    sys.exit(main())
