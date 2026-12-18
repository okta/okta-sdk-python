# The Okta software accompanied by this notice is provided pursuant to the following terms:
# Copyright © 2025-Present, Okta, Inc.
# Licensed under the Apache License, Version 2.0 (the "License"); you may not use this file except in compliance with the
# License.
# You may obtain a copy of the License at http://www.apache.org/licenses/LICENSE-2.0.
# Unless required by applicable law or agreed to in writing, software distributed under the License is distributed on an
# "AS IS" BASIS, WITHOUT WARRANTIES OR CONDITIONS OF ANY KIND, either express or implied.
# See the License for the specific language governing permissions and limitations under the License.
# coding: utf-8

"""
Lenient parsing of API responses that don't match the SDK models.

The Okta API can return values the generated models don't expect: a new enum value, a field with a different
type, a missing required field or a new discriminator value. Strict parsing turns any of these into an exception
that discards the whole response, even when the rest of it is valid.

While an API response is being deserialized (``lenient_response_parsing()``, entered by
``ApiClient.response_deserialize`` unless ``strictDeserialization`` is enabled), the helpers in this module keep
every value that does validate, store the values that don't as raw pydantic extras under their JSON names (so
``to_dict()`` sends them back unchanged) and record each mismatch. When the response is done, one
``SchemaDriftWarning`` lists every mismatch for that API call.

Outside that context every helper behaves exactly like the strict code it replaces. A customer calling
``Model.from_dict()`` or a model constructor directly gets the same validation errors as before.

It also holds the deprecated aliases for 3.x field names that v4.0.0 renamed or removed
(``RenamedField``, ``map_renamed_fields``, ``renamed_field_property``, ``map_removed_fields``,
``removed_field_property``). Models tagged with ``x-okta-renamed-properties`` / ``x-okta-removed-properties`` in
``openapi/api.yaml`` call them; old names keep working with a ``DeprecationWarning`` until v5.0.0.

This module is hand-written, not generated. The generated models and ``ApiClient`` call into it.
"""

import json
import typing
import warnings
from contextlib import contextmanager
from contextvars import ContextVar
from dataclasses import dataclass, field
from typing import Any, Callable, Dict, Iterator, List, NamedTuple, Optional, Sequence, Tuple, Type, TypeVar

from pydantic import BaseModel, ValidationError

__all__ = [
    "SchemaDriftWarning",
    "lenient_response_parsing",
    "strict_parsing",
    "is_lenient",
    "record_drift",
    "validate_model",
    "handle_unknown_discriminator",
    "parse_composed",
    "RenamedField",
    "map_renamed_fields",
    "renamed_field_property",
    "map_removed_fields",
    "removed_field_property",
]

ModelT = TypeVar("ModelT", bound=BaseModel)

# Exceptions a generated ``from_dict()`` can raise while it builds nested models from a response that doesn't
# match the schema (pydantic's ValidationError is a ValueError).
BUILD_ERRORS: Tuple[Type[BaseException], ...] = (ValueError, TypeError, AttributeError, KeyError)

_MAX_VALUE_LEN = 60
_MAX_PROBLEM_LEN = 200
_STRICT_HINT = "Set strictDeserialization to true in the client configuration to raise an error instead."


class SchemaDriftWarning(UserWarning):
    """An API response didn't match the SDK models; the mismatched values were kept as raw values."""


@dataclass(frozen=True)
class _Drift:
    model: str
    field: str
    json_key: str
    problem: str
    value: str


@dataclass
class _State:
    drifts: List[_Drift] = field(default_factory=list)


_STATE: ContextVar[Optional[_State]] = ContextVar("okta_schema_compat_state", default=None)


def is_lenient() -> bool:
    """True while an API response is being deserialized in lenient mode."""
    return _STATE.get() is not None


@contextmanager
def lenient_response_parsing(operation: str) -> Iterator[None]:
    """Deserialize leniently inside this block, then emit one ``SchemaDriftWarning`` for ``operation``."""
    state = _State()
    token = _STATE.set(state)
    try:
        yield
    finally:
        _STATE.reset(token)
    if state.drifts:
        warnings.warn(_format_warning(operation, state.drifts), SchemaDriftWarning, stacklevel=4)


@contextmanager
def strict_parsing() -> Iterator[None]:
    """Turn lenient parsing off inside this block (used to try oneOf/anyOf variants)."""
    token = _STATE.set(None)
    try:
        yield
    finally:
        _STATE.reset(token)


@contextmanager
def _capture() -> Iterator[_State]:
    """Lenient parsing that records drifts in a separate list, so they can be compared or discarded."""
    state = _State()
    token = _STATE.set(state)
    try:
        yield state
    finally:
        _STATE.reset(token)


def record_drift(model: str, field_name: str, json_key: str, problem: str, value: str = "") -> None:
    """Record one mismatch for the current response. Does nothing outside lenient mode."""
    state = _STATE.get()
    if state is not None:
        state.drifts.append(_Drift(model, field_name, json_key, problem, value))


def _format_warning(operation: str, drifts: Sequence[_Drift]) -> str:
    counts: Dict[_Drift, int] = {}
    for drift in drifts:
        counts[drift] = counts.get(drift, 0) + 1
    lines = [
        f"{operation}: the API response didn't match the SDK models in {len(counts)} place(s). The response was "
        "returned anyway: mismatched values are kept as raw values (see the model's model_extra and to_dict()) "
        "and missing required fields are None."
    ]
    for drift, count in counts.items():
        line = f"{drift.model}.{drift.field}" if drift.field else drift.model
        if drift.json_key and drift.json_key != drift.field:
            line += f' (JSON "{drift.json_key}")'
        if drift.value:
            line += f" = {drift.value}"
        if count > 1:
            line += f" (x{count})"
        problem = drift.problem if len(drift.problem) <= _MAX_PROBLEM_LEN else drift.problem[: _MAX_PROBLEM_LEN - 3] + "..."
        lines.append(f"  {line}: {problem}")
    lines.append(_STRICT_HINT)
    return "\n".join(lines)


def _describe_value(value: Any, error_type: str) -> str:
    """Show the value only for enum-style mismatches (codes, not customer data); otherwise just its type."""
    if error_type in ("enum", "literal_error", "unknown_type") and isinstance(value, (str, int, float, bool)):
        text = repr(value)
        return text if len(text) <= _MAX_VALUE_LEN else text[: _MAX_VALUE_LEN - 3] + "..."
    return f"<{type(value).__name__}>"


def _first_error(exc: ValidationError) -> Tuple[str, str]:
    errors = exc.errors()
    if not errors:
        return "invalid", "value_error"
    err = errors[0]
    msg = str(err.get("msg", "invalid"))
    err_type = str(err.get("type", "value_error"))
    # generated enum validators raise ValueError("must be one of enum values (...)")
    if err_type == "value_error" and "must be one of enum values" in msg:
        err_type = "enum"
    loc = ".".join(str(part) for part in err.get("loc", ())[1:])
    if loc:
        msg = f"{loc}: {msg}"
    return msg, err_type


def _model_target(annotation: Any) -> Tuple[Optional[str], Optional[Type[BaseModel]]]:
    """Return ("model", cls) or ("list", cls) when a field holds a model or a list of models."""
    args = typing.get_args(annotation)
    origin = typing.get_origin(annotation)
    if origin is typing.Union:
        non_none = [a for a in args if a is not type(None)]
        if len(non_none) == 1:
            return _model_target(non_none[0])
        return None, None
    if origin in (list, List):
        if args and isinstance(args[0], type) and issubclass(args[0], BaseModel):
            return "list", args[0]
        return None, None
    if isinstance(annotation, type) and issubclass(annotation, BaseModel):
        return "model", annotation
    return None, None


def _parse_nested(target: Type[BaseModel], value: Any) -> Any:
    parse: Callable[[Any], Any] = getattr(target, "from_dict", target.model_validate)
    return parse(value)


def _lenient_nested(annotation: Any, value: Any) -> Tuple[bool, Any]:
    """Build a nested model (or list of models) leniently through its own from_dict()."""
    kind, target = _model_target(annotation)
    if target is None:
        return False, None
    if kind == "model" and isinstance(value, dict):
        return True, _parse_nested(target, value)
    if kind == "list" and isinstance(value, list):
        return True, [_parse_nested(target, item) if isinstance(item, dict) else item for item in value]
    return False, None


def validate_model(cls: Type[ModelT], data: Any) -> ModelT:
    """``cls.model_validate(data)``; in lenient mode, keeps the valid fields and the mismatched ones as raw values.

    Only top-level fields are degraded: nested models handle their own mismatches in their own ``from_dict()``,
    so one bad nested object doesn't affect its siblings.
    """
    try:
        return cls.model_validate(data)
    except ValidationError:
        if not is_lenient() or not isinstance(data, dict):
            raise

    model_name = cls.__name__
    by_alias = {(info.alias or name): name for name, info in cls.model_fields.items()}
    missing = [
        name
        for name, info in cls.model_fields.items()
        if info.is_required() and (info.alias or name) not in data and name not in data
    ]
    # missing required fields are set to None so attribute access works, but not marked as set, so to_dict()
    # doesn't start sending them
    instance = cls.model_construct(**{name: None for name in missing})
    for name in missing:
        instance.__pydantic_fields_set__.discard(name)
        record_drift(model_name, name, cls.model_fields[name].alias or name, "required field missing")
    extra = instance.__pydantic_extra__ if instance.__pydantic_extra__ is not None else {}

    for key, value in data.items():
        field_name = by_alias.get(key)
        if field_name is None:
            extra[key] = value
            continue
        name = field_name
        built, nested = False, None
        if value is not None:
            try:
                built, nested = _lenient_nested(cls.model_fields[name].annotation, value)
            except BUILD_ERRORS:
                built = False
        try:
            setattr(instance, name, nested if built else value)
            continue
        except ValidationError as exc:
            problem, err_type = _first_error(exc)
        except BUILD_ERRORS as exc:
            problem, err_type = str(exc), "value_error"
        object.__setattr__(instance, name, None)
        instance.__pydantic_fields_set__.discard(name)
        if value is None:
            # a required field the response left out (from_dict() passes absent keys as None)
            record_drift(model_name, name, key, "required field missing")
            continue
        extra[key] = value
        record_drift(model_name, name, key, problem, _describe_value(value, err_type))

    object.__setattr__(instance, "__pydantic_extra__", extra)
    return instance


def handle_unknown_discriminator(cls: Type[BaseModel], obj: Dict[str, Any], property_name: str, message: str) -> Any:
    """Unknown discriminator value: in lenient mode return the base model with a drift record, else raise.

    Returns ``Any`` because the generated ``from_dict()`` of a discriminator parent is annotated with its subclasses
    only, and in lenient mode this returns the parent class itself.
    """
    if not is_lenient() or not isinstance(obj, dict):
        raise ValueError(message)
    with _capture() as captured:
        instance = validate_model(cls, obj)
    record_drift(
        cls.__name__,
        "",
        property_name,
        f'unknown "{property_name}" value; returned as the base {cls.__name__} model',
        _describe_value(obj.get(property_name), "unknown_type"),
    )
    # the discriminator field itself fails validation too; it is already reported above
    state = _STATE.get()
    if state is not None:
        state.drifts.extend(d for d in captured.drifts if d.json_key != property_name)
    return instance


def parse_composed(cls: Type[ModelT], json_str: Any, strict_parse: Callable[[Any], ModelT],
                   variants: Sequence[type]) -> ModelT:
    """oneOf/anyOf wrapper: match variants strictly; in lenient mode fall back to the closest variant.

    Variants are always matched strictly first, so a variant that only matches leniently can't win over one that
    matches exactly. If none matches in lenient mode, each model variant is parsed leniently and the one with the
    fewest mismatched fields is used. With no variant or a tie, the raw JSON value is kept as ``actual_instance``.
    """
    if not is_lenient():
        return strict_parse(json_str)
    # only model variants can be parsed leniently (oneOf/anyOf variants can also be enums or primitives)
    model_variants = [v for v in variants if isinstance(v, type) and issubclass(v, BaseModel)]
    with strict_parsing():
        try:
            return strict_parse(json_str)
        except BUILD_ERRORS:
            pass
    try:
        data = json.loads(json_str) if isinstance(json_str, (str, bytes, bytearray)) else json_str
    except ValueError:
        data = json_str

    best: List[Tuple[int, Any, List[_Drift]]] = []
    if isinstance(data, dict):
        for variant in model_variants:
            with _capture() as captured:
                try:
                    candidate = _parse_nested(variant, data)
                except BUILD_ERRORS:
                    continue
            score = len(captured.drifts)
            if not best or score < best[0][0]:
                best = [(score, candidate, captured.drifts)]
            elif score == best[0][0]:
                best.append((score, candidate, captured.drifts))

    if len(best) == 1:
        _, candidate, drifts = best[0]
        state = _STATE.get()
        if state is not None:
            state.drifts.extend(drifts)
        record_drift(cls.__name__, "", "", f"no variant matched exactly; parsed as {type(candidate).__name__}")
        return cls.model_construct(actual_instance=candidate)

    record_drift(cls.__name__, "", "", "no single variant matched; kept the raw JSON value as actual_instance")
    return cls.model_construct(actual_instance=data)


# ------------------------------------------------------------------ deprecated 3.x field names (removed in v5.0.0)

_REMOVAL = "and will be removed in v5.0.0"


class RenamedField(NamedTuple):
    """A field v4.0.0 renamed: its 3.x Python and JSON names and its new ones."""

    old_field: str
    old_json: str
    new_field: str
    new_json: str


def _warn(message: str) -> None:
    # stacklevel 4: model constructor / from_dict -> pydantic -> validator -> here
    warnings.warn(message, DeprecationWarning, stacklevel=4)


def _plain(value: Any) -> Any:
    """Turn models (for example 3.x item models that v4 replaced) into dicts so the new field can validate them."""
    if isinstance(value, BaseModel):
        to_dict = getattr(value, "to_dict", None)
        return to_dict() if callable(to_dict) else value.model_dump(by_alias=True, exclude_none=True)
    if isinstance(value, list):
        return [_plain(item) for item in value]
    return value


def map_renamed_fields(cls: Type[BaseModel], data: Any, renamed: Sequence[RenamedField]) -> Any:
    """Before validation: move values given under a 3.x name (keyword argument or JSON key) to the new field.

    The new field keeps its value if one was given, unless it is just the field's default (``from_dict()`` fills
    in defaults before validation, so a default there doesn't mean the caller chose it).
    """
    if not isinstance(data, dict):
        return data
    data = dict(data)
    model = cls.__name__
    for r in renamed:
        info = cls.model_fields.get(r.new_field)
        default = None if info is None or info.is_required() else info.default
        for old_key in dict.fromkeys((r.old_json, r.old_field)):
            if old_key not in data or old_key in (r.new_json, r.new_field):
                continue
            value = data.pop(old_key)
            _warn(f"{model}.{r.old_field} ({r.old_json!r}) is deprecated {_REMOVAL}; use {model}.{r.new_field} "
                  f"({r.new_json!r}).")
            current = data.get(r.new_json, data.get(r.new_field))
            if current is None or current == default:
                data.pop(r.new_field, None)
                data[r.new_json] = _plain(value)
    return data


def renamed_field_property(model: str, old_field: str, new_field: str) -> property:
    """Deprecated attribute ``old_field`` that reads and writes the renamed field ``new_field``."""

    # ``model`` is the class that declares the field; warnings name the class actually used (it can be a subclass)
    def getter(self: BaseModel) -> Any:
        name = type(self).__name__
        warnings.warn(f"{name}.{old_field} is deprecated {_REMOVAL}; use {name}.{new_field}.", DeprecationWarning,
                      stacklevel=2)
        return getattr(self, new_field)

    def setter(self: BaseModel, value: Any) -> None:
        name = type(self).__name__
        warnings.warn(f"{name}.{old_field} is deprecated {_REMOVAL}; use {name}.{new_field}.", DeprecationWarning,
                      stacklevel=2)
        setattr(self, new_field, _plain(value))

    return property(getter, setter, doc=f"Deprecated: use ``{new_field}``.")


def map_removed_fields(cls: Type[BaseModel], data: Any, removed: Sequence[Tuple[str, str]]) -> Any:
    """Before validation: a removed 3.x field given by its Python name is kept under its JSON name, so it is sent."""
    if not isinstance(data, dict):
        return data
    data = dict(data)
    model = cls.__name__
    for field_name, json_name in removed:
        if field_name in data and field_name != json_name:
            _warn(f"{model}.{field_name} was removed from the Okta API schema and is deprecated {_REMOVAL}. The value "
                  f"is sent as {json_name!r}; the API may ignore it.")
            data.setdefault(json_name, data.pop(field_name))
    return data


def _raw_store(self: BaseModel) -> Dict[str, Any]:
    """Where a model keeps fields its schema doesn't define: additional_properties if it has one, else extras."""
    additional = self.__dict__.get("additional_properties")
    if isinstance(additional, dict):
        return additional
    if self.__pydantic_extra__ is None:
        object.__setattr__(self, "__pydantic_extra__", {})
    return self.__pydantic_extra__  # type: ignore[return-value]


def removed_field_property(model: str, field_name: str, json_name: str) -> property:
    """Deprecated attribute for a field v4.0.0 removed: reads the raw value if the API still sends it; writes are sent."""
    def message(self: BaseModel) -> str:
        # ``model`` is the class that declares the field; warnings name the class actually used (it can be a subclass)
        return f"{type(self).__name__}.{field_name} was removed from the Okta API schema and is deprecated {_REMOVAL}."

    def getter(self: BaseModel) -> Any:
        warnings.warn(message(self), DeprecationWarning, stacklevel=2)
        for store in (self.__dict__.get("additional_properties"), self.__pydantic_extra__):
            if isinstance(store, dict):
                for key in (json_name, field_name):
                    if key in store:
                        return store[key]
        return None

    def setter(self: BaseModel, value: Any) -> None:
        warnings.warn(message(self) + " The value is sent, but the API may ignore it.", DeprecationWarning, stacklevel=2)
        extra = self.__pydantic_extra__
        if extra is not None:
            extra.pop(field_name, None)
        _raw_store(self)[json_name] = value

    return property(getter, setter, doc="Deprecated: removed from the Okta API schema.")
