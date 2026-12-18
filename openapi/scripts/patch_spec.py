"""Re-apply the SDK's hand patches to a freshly built upstream spec.

The upstream spec (okta-oas3, `management-minimal.yaml`) is copied to `openapi/api-latest.yaml` on each
spec refresh. Running this script re-applies every SDK-specific change that `openapi/api.yaml` carries,
then `api-latest.yaml` replaces `api.yaml`:

    python -I openapi/scripts/patch_spec.py openapi/api.yaml openapi/api-latest.yaml

The first argument is the current (already patched) spec. Some patches copy schemas from it. The second
is edited in place. Every patch checks whether it is already applied, so running the script on an
already-patched spec changes nothing. Each patch is logged; read the log after a refresh, because a
`WARN` line means a patch target moved or disappeared upstream.

Add a new hand patch here (not only in `api.yaml`), or the next spec refresh silently drops it.
"""
import sys

OLD_PATH, NEW_PATH = sys.argv[1], sys.argv[2]
old_lines = open(OLD_PATH).read().split("\n")
lines = open(NEW_PATH).read().split("\n")
log = []

SCHEMA_INDENT = 4  # components.schemas.<Name>:


def ind(s):
    return len(s) - len(s.lstrip(" "))


def find_schemas_start(ls):
    for i, ln in enumerate(ls):
        if ln == "  schemas:":
            return i
    raise SystemExit("no components.schemas")


def schema_block(ls, name):
    """Return (start, end) line indexes of components.schemas.<name> (end exclusive)."""
    s0 = find_schemas_start(ls)
    hdr = " " * SCHEMA_INDENT + name + ":"
    for i in range(s0 + 1, len(ls)):
        if ls[i] == hdr:
            j = i + 1
            while j < len(ls) and (ls[j].strip() == "" or ind(ls[j]) > SCHEMA_INDENT):
                j += 1
            return i, j
        if ls[i] and ind(ls[i]) < SCHEMA_INDENT and i > s0 + 1:
            break
    return None


def sub_block(ls, start, end, key, indent):
    """Find `key:` at exact indent within [start,end). Returns (i, j) exclusive end."""
    pref = " " * indent + key + ":"
    for i in range(start, end):
        if ls[i] == pref or ls[i].startswith(pref + " "):
            j = i + 1
            while j < end and (ls[j].strip() == "" or ind(ls[j]) > indent):
                j += 1
            return i, j
    return None


def replace(ls, i, j, new):
    ls[i:j] = new


# ---------------------------------------------------------------- Success schema
def add_schema_from_old(name, before=None):
    if schema_block(lines, name):
        log.append(f"skip: schema {name} already present")
        return
    ob = schema_block(old_lines, name)
    block = old_lines[ob[0]:ob[1]]
    while block and block[-1].strip() == "":
        block.pop()
    # insert in alphabetical position among schema headers
    s0 = find_schemas_start(lines)
    pos = None
    i = s0 + 1
    while i < len(lines):
        ln = lines[i]
        if ln and ind(ln) < SCHEMA_INDENT:
            pos = i
            break
        if ind(ln) == SCHEMA_INDENT and ln.endswith(":") and not ln.strip().startswith("-"):
            nm = ln.strip()[:-1]
            if nm.lower() > name.lower():
                pos = i
                break
        i += 1
    lines[pos:pos] = block
    log.append(f"added schema {name} ({len(block)} lines) at line {pos + 1}")


for nm in ["Success", "UserTypeRef", "ActiveDirectoryApplication",
           "ActiveDirectoryApplicationSettings", "ActiveDirectoryApplicationSettingsApplication"]:
    add_schema_from_old(nm)

# ------------------------------------------------- Success responses on 15 ops
SUCCESS_OPS = {
    # operationId: response code
    "activateApplication": "200", "deactivateApplication": "200",
    "updateGroupMembership": "200",  # was updateADGroupMembership
    "assignAppTargetToAdminRoleForGroup": "200",
    "subscribeByNotificationTypeRole": "200", "unsubscribeByNotificationTypeRole": "200",
    "deactivateUser": "200", "resetFactors": "200", "suspendUser": "200",
    "unlockUser": "200", "unsuspendUser": "200",
    "assignAllAppsAsTargetToRoleForUser": "200",
    "assignAppTargetToAdminRoleForUser": "204",
    "subscribeByNotificationTypeUser": "200", "unsubscribeByNotificationTypeUser": "200",
}
paths_start = lines.index("paths:")
comp_start = lines.index("components:")
for opid, code in SUCCESS_OPS.items():
    idx = [i for i in range(paths_start, comp_start) if lines[i].strip() == f"operationId: {opid}"]
    assert len(idx) == 1, (opid, idx)
    op_ind = ind(lines[idx[0]])
    # find op block bounds
    s = idx[0]
    while ind(lines[s]) >= op_ind:
        s -= 1
    e = idx[0] + 1
    while e < comp_start and (lines[e].strip() == "" or ind(lines[e]) >= op_ind):
        e += 1
    rb = sub_block(lines, s + 1, e, "responses", op_ind)
    cb = sub_block(lines, rb[0] + 1, rb[1], f"'{code}'", op_ind + 2) or \
        sub_block(lines, rb[0] + 1, rb[1], f'"{code}"', op_ind + 2) or \
        sub_block(lines, rb[0] + 1, rb[1], code, op_ind + 2)
    assert cb, (opid, code)
    body = lines[cb[0] + 1:cb[1]]
    if any("schemas/Success" in b for b in body):
        log.append(f"skip: {opid} already Success")
        continue
    p = " " * (op_ind + 4)
    desc = [b for b in body if b.strip().startswith("description:")]
    # keep everything except a `content:` sub-block, then add the Success content
    keep = []
    k = 0
    while k < len(body):
        b = body[k]
        if ind(b) == op_ind + 4 and b.strip().startswith("content:"):
            k += 1
            while k < len(body) and (body[k].strip() == "" or ind(body[k]) > op_ind + 4):
                k += 1
            continue
        keep.append(b)
        k += 1
    new = keep + [
        p + "content:",
        p + "  application/json:",
        p + "    schema:",
        p + "      $ref: '#/components/schemas/Success'",
    ]
    replace(lines, cb[0] + 1, cb[1], new)
    log.append(f"Success -> {opid} {code} (desc={desc[0].strip() if desc else None})")


# ------------------------------------------------------------ #13 Application
b = schema_block(lines, "Application")
blk = lines[b[0]:b[1]]
txt = "\n".join(blk)
if "x-json-converter" not in txt:
    lines.insert(b[0] + 1, "      x-json-converter: ApplicationJsonConverter")
    log.append("Application: + x-json-converter")
b = schema_block(lines, "Application")
pb = sub_block(lines, b[0] + 1, b[1], "properties", 6)
sb = sub_block(lines, pb[0] + 1, pb[1], "signOnMode", 8)
if not any("nullable: true" in ln for ln in lines[sb[0]:sb[1]]):
    lines.insert(sb[1], "          nullable: true")
    log.append("Application.signOnMode: + nullable: true")
b = schema_block(lines, "Application")
rq = sub_block(lines, b[0] + 1, b[1], "required", 6)
req = lines[rq[0]:rq[1]]
if any(ln.strip() == "- signOnMode" for ln in req):
    req = [ln for ln in req if ln.strip() != "- signOnMode"]
    replace(lines, rq[0], rq[1], req)
    log.append("Application.required: - signOnMode")

# ------------------------------------------------------------ #4 User.type
b = schema_block(lines, "User")
pb = sub_block(lines, b[0] + 1, b[1], "properties", 6)
tb = sub_block(lines, pb[0] + 1, pb[1], "type", 8)
if "UserTypeRef" not in "\n".join(lines[tb[0]:tb[1]]):
    replace(lines, tb[0], tb[1], ["        type:", "          $ref: '#/components/schemas/UserTypeRef'"])
    log.append("User.type -> $ref UserTypeRef")

# ------------------------------------------------------------ #12 DomainValidationStatus
b = schema_block(lines, "DomainValidationStatus")
eb = sub_block(lines, b[0] + 1, b[1], "enum", 6)
if not any("FAILED_TO_VERIFY" in ln for ln in lines[eb[0]:eb[1]]):
    item_ind = " " * ind(lines[eb[0] + 1])
    lines.insert(eb[1], item_ind + "- FAILED_TO_VERIFY")
    log.append("DomainValidationStatus: + FAILED_TO_VERIFY")

# ------------------------------------------------------------ #16 OtpTotpAlgorithm
b = schema_block(lines, "OtpTotpAlgorithm")
for i in range(b[0], b[1]):
    if "HMacSHA" in lines[i]:
        lines[i] = lines[i].replace("HMacSHA", "HMACSHA")
log.append("OtpTotpAlgorithm: HMacSHA* -> HMACSHA*")


# ------------------------------------- #10/#11 + new: merge sibling properties into allOf
def merge_sibling_props(name):
    """Move schema-level `properties` (and `required`) into a new trailing allOf member."""
    b = schema_block(lines, name)
    if not b:
        log.append(f"WARN: {name} missing")
        return
    a = sub_block(lines, b[0] + 1, b[1], "allOf", 6)
    p = sub_block(lines, b[0] + 1, b[1], "properties", 6)
    if not a or not p:
        log.append(f"skip: {name} has no sibling allOf+properties")
        return
    r = sub_block(lines, b[0] + 1, b[1], "required", 6)
    t = sub_block(lines, b[0] + 1, b[1], "type", 6)
    moved = []
    member = ["        - type: object"]
    for blk in [p, r]:
        if blk:
            # re-indent by +4 (6 -> 10) under the "- " list item
            for ln in lines[blk[0]:blk[1]]:
                member.append(("    " + ln) if ln.strip() else ln)
            moved.append(blk)
    # remove moved blocks (and schema-level `type: object`, which is now in the member), bottom-up
    removals = sorted(moved + ([t] if t else []), key=lambda x: -x[0])
    # compute insertion point = end of allOf block (before removals shift it)
    a_end = a[1]
    for rr in removals:
        if rr[0] < a_end:
            a_end -= (rr[1] - rr[0])
        del lines[rr[0]:rr[1]]
    lines[a_end:a_end] = member
    log.append(f"{name}: sibling properties{' + required' if r else ''} merged into allOf")


SIBLING = [
    # approved #11 (EmailDomain) and #10 (JWKS)
    "EmailDomain", "EmailDomainResponse", "EmailDomainResponseWithEmbedded",
    "OAuth2ClientJsonWebKeyECRequest", "OAuth2ClientJsonWebKeyECResponse",
    "OAuth2ClientJsonWebKeyRsaRequest", "OAuth2ClientJsonWebKeyRsaResponse",
    # approved in Phase 2 (decision 1): same generator data-loss bug
    "AppConfigActiveDirectory", "AppConfigOffice365", "BrandWithEmbedded", "EntityRiskPolicy",
    "InlineHookHttpConfig", "InlineHookHttpConfigCreate", "InlineHookOAuthBasicConfig",
    "InlineHookOAuthClientSecretConfig", "InlineHookOAuthClientSecretConfigCreate",
    "InlineHookOAuthPrivateKeyJwtConfig", "OAuth2ClientJsonEncryptionKeyRequest",
    "OAuth2ClientJsonEncryptionKeyResponse", "WorkflowsValidationDetailProvider",
]
for nm in SIBLING:
    merge_sibling_props(nm)


# ---------------------------------- #10 JWKS response nullability (after merge)
def set_nullable_in(schema, prop, value="true"):
    b = schema_block(lines, schema)
    for i in range(b[0], b[1]):
        if lines[i].strip() in (f"{prop}:", f"'{prop}':", f'"{prop}":'):
            pi = ind(lines[i])
            j = i + 1
            while j < b[1] and ind(lines[j]) > pi:
                if ind(lines[j]) == pi + 2 and lines[j].strip().startswith("nullable:"):
                    lines[j] = " " * (pi + 2) + f"nullable: {value}"
                    log.append(f"{schema}.{prop}: nullable -> {value}")
                    return
                j += 1
            lines.insert(j, " " * (pi + 2) + f"nullable: {value}")
            log.append(f"{schema}.{prop}: + nullable {value}")
            return
    log.append(f"WARN: {schema}.{prop} not found")


set_nullable_in("OAuth2ClientJsonWebKeyRsaResponse", "e")
set_nullable_in("OAuth2ClientJsonWebKeyRsaResponse", "n")
set_nullable_in("OAuth2ClientJsonWebKeyResponseBase", "created")
set_nullable_in("OAuth2ClientJsonWebKeyResponseBase", "lastUpdated")


def add_props_to_last_allof_member(schema, prop_lines):
    b = schema_block(lines, schema)
    blk = "\n".join(lines[b[0]:b[1]])
    names = [pl.strip()[:-1] for pl in prop_lines if ind(pl) == 0 and pl.endswith(":")]
    if all(f"            {n}:" in blk for n in names):
        log.append(f"skip: {schema} already has {names}")
        return
    # find "          properties:" (member properties, indent 10) and append at its end
    p = sub_block(lines, b[0] + 1, b[1], "properties", 10)
    lines[p[1]:p[1]] = ["            " + pl if pl.strip() else pl for pl in prop_lines]
    log.append(f"{schema}: + {names}")


JWK_RESP_EXTRA = [
    "alg:",
    "  type: string",
    "  description: Algorithm used in the key",
    "  example: RS256",
    "  nullable: true",
    "use:",
    "  type: string",
    "  description: Acceptable use of the JSON Web Key",
    "  example: sig",
    "  nullable: true",
    "  enum:",
    "    - sig",
]
# re-indent: these lines are relative; first-level keys at indent 0
add_props_to_last_allof_member("OAuth2ClientJsonWebKeyRsaResponse", JWK_RESP_EXTRA)
add_props_to_last_allof_member("OAuth2ClientJsonWebKeyECResponse", JWK_RESP_EXTRA)


# ---------------------------------- single-ref allOf wrappers -> sibling $ref
def unwrap(schema, prop):
    b = schema_block(lines, schema)
    # search at any depth within the schema for "<prop>:" followed by allOf
    for i in range(b[0], b[1]):
        if lines[i].strip() == f"{prop}:":
            pi = ind(lines[i])
            j = i + 1
            end = j
            while end < b[1] and ind(lines[end]) > pi:
                end += 1
            body = lines[j:end]
            ai = [k for k, ln in enumerate(body) if ind(ln) == pi + 2 and ln.strip() == "allOf:"]
            if not ai:
                continue
            k0 = ai[0]
            k1 = k0 + 1
            while k1 < len(body) and ind(body[k1]) > pi + 2:
                k1 += 1
            items = body[k0 + 1:k1]
            # each list item "- key: value" at indent pi+4 (single key each)
            entries = []
            for ln in items:
                s = ln.strip()
                if ind(ln) == pi + 4 and s.startswith("- "):
                    entries.append(s[2:])
                elif ind(ln) == pi + 6:
                    entries.append(s)  # continuation key of same item
                else:
                    raise SystemExit(f"unexpected allOf layout {schema}.{prop}: {ln!r}")
            refs = [e for e in entries if e.startswith("$ref:")]
            assert len(refs) == 1, (schema, prop, entries)
            others = [e for e in entries if not e.startswith("$ref:")]
            q = " " * (pi + 2)
            newbody = body[:k0] + [q + refs[0]] + [q + e for e in others] + body[k1:]
            replace(lines, j, end, newbody)
            log.append(f"unwrap {schema}.{prop}: allOf[{len(entries)}] -> $ref + {len(others)} sibling(s)")
            return
    log.append(f"skip: {schema}.{prop} has no allOf wrapper (already unwrapped, or moved upstream)")


UNWRAP = [
    ("ApplicationFeature", "status"), ("AuthenticatorBase", "status"),
    ("AuthenticatorMethodBase", "status"), ("AuthenticatorMethodTac", "status"),
    ("CreateOrUpdatePolicy", "status"), ("CustomRole", "status"),
    ("DomainLinks", "classicBrand"), ("LifecycleCreateSettingObject", "status"),
    ("LifecycleDeactivateSettingObject", "status"), ("PasswordPolicyRecoveryEmail", "status"),
    ("PasswordPolicyRecoveryFactorSettings", "status"), ("PasswordPolicyRecoveryQuestion", "status"),
    ("PasswordSettingObject", "status"), ("Policy", "status"), ("PolicyCommon", "status"),
    ("PolicyRule", "status"), ("ProfileSettingObject", "status"), ("StandardRole", "status"),
    ("SupportedMethods", "status"), ("AppUser", "created"), ("AppUser", "lastUpdated"),
]
for s, p in UNWRAP:
    unwrap(s, p)


# ------------------------------------------------ Phase 3 round 2 (post-regen findings)
def prop_block(schema, prop):
    b = schema_block(lines, schema)
    pb = sub_block(lines, b[0] + 1, b[1], "properties", 6)
    return sub_block(lines, pb[0] + 1, pb[1], prop, 8)


# (a) `type:` beside `$ref` makes generator 7.7.0 drop the referenced model (-> Dict/StrictStr).
#     OAS 3.0 ignores $ref siblings anyway. Only the 3 that are new upstream; HEAD's 9 are left as-is.
for s, p in [("CreateGroupPushMappingRequest", "status"), ("GroupPushMapping", "appConfig"), ("UserDevice", "device")]:
    i, j = prop_block(s, p)
    blk = lines[i:j]
    if any(ln.strip().startswith("$ref:") for ln in blk) and any(ln.strip().startswith("type:") for ln in blk):
        lines[i:j] = [ln for ln in blk if not (ind(ln) == 10 and ln.strip().startswith("type:"))]
        log.append(f"{s}.{p}: removed `type:` sibling of $ref")

# (b) ProfileMapping(.Request).properties is a map of ProfileMappingProperty, not a single one (upstream bug).
for s in ["ProfileMapping", "ProfileMappingRequest"]:
    i, j = prop_block(s, "properties")
    blk = lines[i:j]
    if not any("additionalProperties" in ln for ln in blk):
        new = []
        for ln in blk:
            if ind(ln) == 10 and ln.strip().startswith("$ref:"):
                new += ["          additionalProperties:", "  " + ln]
            else:
                new.append(ln)
        lines[i:j] = new
        log.append(f"{s}.properties: $ref -> additionalProperties.$ref")

# (c) generator gives SecretStr only to an unconstrained `format: password`; upstream added min/maxLength.
i, j = prop_block("AppServiceAccount", "password")
blk = lines[i:j]
kept = [ln for ln in blk if not (ind(ln) == 10 and ln.strip().split(":")[0] in ("minLength", "maxLength"))]
if kept != blk:
    lines[i:j] = kept
    log.append("AppServiceAccount.password: removed minLength/maxLength (keeps SecretStr)")

# (d) upstream x-enum-varnames is mis-ordered and makes the default render as NUMBER_COMMA.
b = schema_block(lines, "CsvImportSettingsValueDelimiter")
k = sub_block(lines, b[0] + 1, b[1], "x-enum-varnames", 6)
if k:
    del lines[k[0]:k[1]]
    log.append("CsvImportSettingsValueDelimiter: removed x-enum-varnames")

# ------------------------------------------------ Phase 3 round 3 (integration-test findings)
# (e) HttpMethod lost PATCH upstream, but the live API returns it in _links hints.allow -> Device responses fail to parse.
b = schema_block(lines, "HttpMethod")
eb = sub_block(lines, b[0] + 1, b[1], "enum", 6)
if not any(ln.strip() == "- PATCH" for ln in lines[eb[0]:eb[1]]):
    pos = next(i for i in range(eb[0] + 1, eb[1]) if lines[i].strip() == "- POST")
    lines.insert(pos, "        - PATCH")
    log.append("HttpMethod: + PATCH")

# (f) DevicePostureCheck now requires remediationSettings, but create requests and API responses omit it.
b = schema_block(lines, "DevicePostureCheck")
rq = sub_block(lines, b[0] + 1, b[1], "required", 6)
if rq and [ln.strip() for ln in lines[rq[0] + 1:rq[1]]] == ["- remediationSettings"]:
    del lines[rq[0]:rq[1]]
    log.append("DevicePostureCheck: removed required [remediationSettings]")

# (g) Application subtype `name` became a single-value enum upstream. Apps sharing a signOnMode carry other names
#     (e.g. the Okta Admin Console is OPENID_CONNECT with name `saasure`), so list_applications() raised.
#     Restore HEAD's `default:` instead of `enum:`.
for s, val in [("BasicAuthApplication", "template_basic_auth"), ("BookmarkApplication", "bookmark"),
               ("OpenIdConnectApplication", "oidc_client"), ("SecurePasswordStoreApplication", "template_sps"),
               ("WsFederationApplication", "template_wsfed")]:
    b = schema_block(lines, s)
    for i in range(b[0], b[1]):
        if lines[i] == "            name:":
            j = i + 1
            while j < b[1] and ind(lines[j]) > 12:
                j += 1
            blk = lines[i:j]
            if "              enum:" in blk:
                k = blk.index("              enum:")
                assert blk[k + 1].strip() == f"- {val}", (s, blk)
                blk[k:k + 2] = [f"              default: {val}"]
                lines[i:j] = blk
                log.append(f"{s}.name: enum [{val}] -> default {val}")
            break

# (h) createPolicy/replacePolicy body (and createPolicy 200) moved Policy -> CreateOrUpdatePolicy upstream.
#     CreateOrUpdatePolicy is a flat model: it rejects PasswordPolicy/OktaSignOnPolicy/... instances and its
#     to_dict() drops settings/conditions. Restore HEAD's Policy (polymorphic via discriminator).
paths_start = lines.index("paths:")
comp_start = lines.index("components:")
for opid in ("createPolicy", "replacePolicy"):
    i0 = next(i for i in range(paths_start, comp_start) if lines[i].strip() == f"operationId: {opid}")
    op_ind = ind(lines[i0])
    e = i0 + 1
    while e < comp_start and (lines[e].strip() == "" or ind(lines[e]) >= op_ind):
        e += 1
    s = i0
    while ind(lines[s]) >= op_ind:
        s -= 1
    for i in range(s + 1, e):
        if lines[i].strip() == "$ref: '#/components/schemas/CreateOrUpdatePolicy'":
            lines[i] = lines[i].replace("CreateOrUpdatePolicy", "Policy")
            log.append(f"{opid}: CreateOrUpdatePolicy -> Policy (line {i + 1})")

# (i) Backward compatibility with 3.x (removal of the aliases is planned for v5.0.0).
#     The x-okta-* vendor extensions are read only by openapi/templates/model_generic.mustache and model_enum.mustache;
#     the helpers they call are in okta/schema_compat.py.

# (i.1) Okta group profiles are extensible (custom group attributes), and 3.x declared both profile schemas with
#       `additionalProperties: true`. Upstream dropped it, so the models lost `additional_properties` and 3.x code
#       using group.profile.additional_properties[...] broke. Restore it.
for s in ("OktaUserGroupProfile", "OktaActiveDirectoryGroupProfile"):
    b = schema_block(lines, s)
    if "      additionalProperties: true" not in lines[b[0]:b[1]]:
        lines.insert(b[0] + 1, "      additionalProperties: true")
        log.append(f"{s}: + additionalProperties: true")


def add_extension(header, key_indent, key, items):
    """Insert `key:` (a list of mappings) as the first key of the mapping that starts after line `header`."""
    pad = " " * key_indent
    j = header + 1
    while j < len(lines) and (lines[j].strip() == "" or ind(lines[j]) >= key_indent):
        if lines[j] == f"{pad}{key}:":
            return False
        j += 1
    block = [f"{pad}{key}:"]
    for item in items:
        for n, (k, v) in enumerate(item.items()):
            block.append(f"{pad}  {'- ' if n == 0 else '  '}{k}: {v}")
    lines[header + 1:header + 1] = block
    return True


def schema_extension(name, key, items):
    b = schema_block(lines, name)
    if b is None:
        log.append(f"WARN: {name} missing; {key} not added")
    elif add_extension(b[0], SCHEMA_INDENT + 2, key, items):
        log.append(f"{name}: + {key} {[i.get('oldField', i.get('field', i.get('name'))) for i in items]}")


def renamed(old_field, old_json, new_field, new_json):
    return {"oldField": old_field, "oldJson": old_json, "newField": new_field, "newJson": new_json}


# (i.2) Fields v4.0.0 renamed: the 3.x names keep working (keyword argument, JSON key, attribute) with a warning.
#       WorkflowAvailableActionProvider inherits from AvailableActionProvider, so tagging the parent covers both.
for s, items in [
    ("Saml", [renamed("acs", "acs", "acs_urls", "acsUrls")]),
    ("DevicePostureCheck", [renamed("last_update", "lastUpdate", "last_updated", "lastUpdated")]),
    ("SubmissionRequest", [renamed("last_updated_by", "lastUpdatedBy", "updated_by", "updatedBy")]),
    ("SubmissionResponse", [renamed("last_updated_by", "lastUpdatedBy", "updated_by", "updatedBy")]),
    ("AvailableActionProvider", [renamed("url", "url", "link", "link")]),
]:
    schema_extension(s, "x-okta-renamed-properties", items)

# EntitlementTypesInnerAttributes is generated from the inline object entitlementTypes.items.properties.attributes
b = schema_block(lines, "entitlementTypes")
attrs = None
if b is not None:
    it = sub_block(lines, b[0] + 1, b[1], "items", 6)
    pr = it and sub_block(lines, it[0] + 1, it[1], "properties", 8)
    attrs = pr and sub_block(lines, pr[0] + 1, pr[1], "attributes", 10)
if attrs:
    if add_extension(attrs[0], 12, "x-okta-renamed-properties", [renamed("multivalued", "multivalued", "multi_valued", "multiValued")]):
        log.append("entitlementTypes.items.properties.attributes: + x-okta-renamed-properties ['multivalued']")
else:
    log.append("WARN: entitlementTypes.items.properties.attributes missing; x-okta-renamed-properties not added")

# (i.3) Fields the v4.0.0 schema removed: deprecated attributes that read the raw value and send what is set.
#       WorkflowActionProvider inherits from ActionProvider.
for s, fields in [
    ("OktaActiveDirectoryGroupProfile", [("group_scope", "groupScope"), ("group_type", "groupType"), ("managed_by", "managedBy"),
                                         ("object_class", "objectClass"), ("object_sid", "objectSid")]),
    ("OktaUserGroupProfile", [("object_class", "objectClass")]),
    ("SubmissionRequest", [("actions", "actions")]),
    ("SubmissionResponse", [("actions", "actions")]),
    ("ActionProvider", [("url", "url")]),
]:
    schema_extension(s, "x-okta-removed-properties", [{"field": f, "jsonName": j} for f, j in fields])

# (i.4) Enum values v4.0.0 renamed or removed. Checked on a live org: the API accepts OSX and stores it as MACOS;
#       it rejects ANOMALOUS_ASN, which became NEW_ASN. The 3.x names are aliases of the new values.
schema_extension("PolicyPlatformOperatingSystemType", "x-okta-enum-aliases", [{"name": "OSX", "value": "MACOS"}])
schema_extension("BehaviorRuleType", "x-okta-enum-aliases", [{"name": "ANOMALOUS_ASN", "value": "NEW_ASN"}])

open(NEW_PATH, "w").write("\n".join(lines))
print("\n".join(log))
