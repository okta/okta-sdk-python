# Upgrading from 3.x to 4.0.0

**Date:** 2026-12

Version 4.0.0 regenerates the SDK from the latest Okta Management API specification. Client setup, authentication (SSWS and OAuth 2.0 / DPoP), pagination, error handling and the `(result, response, error)` return pattern are unchanged. What changed are a number of APIs and models, to match the published spec.

The complete list of removed, added and modified API methods and models is in [CHANGELOG.md](CHANGELOG.md#400), under **API AND SCHEMA CHANGES FROM VERSION 3.4.7 TO 4.0.0**. This guide covers the changes most likely to need code updates.

Version 4.0.0 also keeps a lot of 3.x code working: custom attributes and other fields the models don't define are sent, responses that don't match the models are returned with a warning instead of an error, and the 3.x names of renamed or removed fields and enum values still work. See [Backward compatibility](#backward-compatibility) at the end of this guide.

## Step 1: Update the SDK version

```
okta>=4.0.0,<5.0.0
```

Python 3.10 or later is required.

## Step 2: Fix imports of removed models

Importing a removed model raises `ImportError` (`from okta.models import X`) or `AttributeError` (`okta.X`). Replace them as follows:

| Removed in 4.0.0 | Use instead |
|---|---|
| `AgentPoolUpdateSetting` | `AgentPoolUpdateSettingRequest` (request) / `AgentPoolUpdateSettingResponse` (response) |
| `EmailServerPost`, `EmailServerRequest`, `EmailServerResponse` | `BaseEmailServerCreate` (request) / `BaseEmailServer` (request and response) |
| `ByDateTimeExpiry`, `ByDurationExpiry` | `GracePeriodExpiry` with a `datetime` or ISO-8601 duration `str` |
| `UserGetSingleton`, `UserGetSingletonAllOfEmbedded` | `User` |
| `AssignRoleToClient200Response` | `ListRolesForClient200ResponseInner` |
| `IdentityProviderPropertiesIdvMetadata` | `IdvMetadata` |
| `SamlAcsInner` | `Saml.acs_urls` |
| `DevicePostureChecks` | Removed from `DeviceAssurance`; there is no replacement |
| `AIAgent*`, `ManagedConnection*`, `PotentialConnection*`, `STS*Connection*`, `IdentityAssertion*Connection*`, `AgentJson*`, `DNSRecord*` | None. These models had no API operations. |

## Step 3: Update removed and renamed methods

### `ApplicationCrossAppAccessConnectionsApi` and `OktaPersonalSettingsApi` are removed

These operations are behind feature flags and are no longer in the published spec, so the methods no longer exist on `Client`. For cross-app access, see `ApplicationXAAConfigurationApi` and `ApplicationInterclientTrustMappingsApi`.

### IdentitySource session methods are removed

`create_identity_source_session`, `list_identity_source_sessions`, `get_identity_source_session`, `delete_identity_source_session` and `start_import_from_identity_source` are no longer in the published spec. The bulk upload methods remain (`upload_identity_source_data_for_upsert`, `upload_identity_source_data_for_delete`), and new group, membership and device methods were added.

### `update_ad_group_membership` is renamed to `update_group_membership`

The arguments are unchanged. `AgentAction` now requires `id` and `parameters` (see Step 5).

**Before:**
```python
result, resp, err = await client.update_ad_group_membership(app_instance_id, agent_action)
```

**After:**
```python
result, resp, err = await client.update_group_membership(app_instance_id, agent_action)
```

## Step 4: Update changed method signatures and return types

### `get_user()` no longer accepts `expand`

**Before:**
```python
user, resp, err = await client.get_user(user_id, expand="blocks")
```

**After:**
```python
user, resp, err = await client.get_user(user_id)   # returns okta.models.User
```

### `expire_password_with_temp_password()` returns `TempPassword`

**Before:**
```python
user, resp, err = await client.expire_password_with_temp_password(user_id)
assert isinstance(user, models.User)
```

**After:**
```python
temp, resp, err = await client.expire_password_with_temp_password(user_id)
print(temp.temp_password)   # okta.models.TempPassword
```

### `get_device()` returns `DeviceWithProviders`

`DeviceWithProviders` has every `Device` field plus `providers`. It is **not** a subclass of `Device`, so `isinstance` checks against `Device` fail.

**Before:**
```python
device, resp, err = await client.get_device(device_id)
assert isinstance(device, models.Device)
```

**After:**
```python
device, resp, err = await client.get_device(device_id)
assert isinstance(device, models.DeviceWithProviders)
print(device.id, device.status, device.providers)
```

### Email servers use the `BaseEmailServer` family

Request and response models are now polymorphic on `authType`. `BaseEmailServer.from_dict()` returns `BASICSMTPAUTH`, `OAUTH2CLIENTCREDENTIALS` or `OAUTH2JWTBEARERGRANT`.

**Before:**
```python
body = models.EmailServerPost(alias="smtp", host="smtp.example.com", port=587,
                              username="user", password="secret")
server, resp, err = await client.create_email_server(email_server_post=body)
```

**After:**
```python
body = models.BaseEmailServerCreate.from_dict({
    "alias": "smtp", "host": "smtp.example.com", "port": 587, "enabled": True,
    "authType": "BASIC_SMTP_AUTH", "username": "user", "password": "secret",
})
server, resp, err = await client.create_email_server(base_email_server_create=body)
# update_email_server(email_server_id, base_email_server=...) takes a BaseEmailServer
```

### Agent pool update settings

**Before:**
```python
settings = models.AgentPoolUpdateSetting(pool_id=pool_id, continue_on_error=True,
                                         release_channel=models.ReleaseChannel.GA)
result, resp, err = await client.update_agent_pools_update_settings(pool_id, settings)
```

**After:**
```python
settings = models.AgentPoolUpdateSettingRequest(
    agent_type=models.AgentType.AD,          # now required
    pool_id=pool_id, continue_on_error=True,
    release_channel=models.ReleaseChannel.GA,
)
result, resp, err = await client.update_agent_pools_update_settings(pool_id, settings)
# result is an AgentPoolUpdateSettingResponse
```

### Adding a JSON Web Key

`OAuth2ClientJsonSigningKeyRequest` is now a `oneOf` wrapper. Build the RSA or EC key model and wrap it. The request models no longer have `alg` or `use`.

**Before:**
```python
key = models.OAuth2ClientJsonSigningKeyRequest(kty="RSA", use="sig", kid="my-key",
                                               e="AQAB", n="...")
added, resp, err = await client.add_jwk(app_id, models.AddJwkRequest(actual_instance=key))
```

**After:**
```python
rsa = models.OAuth2ClientJsonWebKeyRsaRequest(kty="RSA", kid="my-key", e="AQAB", n="...")
key = models.OAuth2ClientJsonSigningKeyRequest(actual_instance=rsa)
added, resp, err = await client.add_jwk(app_id, models.AddJwkRequest(actual_instance=key))
```

### `list_group_owners()`: `search` is replaced by `filter`

**Before:**
```python
owners, resp, err = await client.list_group_owners(group_id, search='type eq "USER"')
```

**After:**
```python
owners, resp, err = await client.list_group_owners(group_id, filter='type eq "USER"')
```

### Other return-type changes

| Method | 3.x | 4.0.0 |
|---|---|---|
| `get_authenticator_settings()`, `get_user_lockout_settings()` | `List[...]` | a single object |
| `get_sign_in_page()` | `PageRoot` | `SignInPageRoot` |
| `assign_role_to_client()`, `retrieve_client_role()` | `AssignRoleToClient200Response` | `ListRolesForClient200ResponseInner` |
| `list_policies(type=...)` | `str` | `PolicyType` (matching strings still work) |

The `RoleBTarget*Api` target-listing methods now accept `limit` up to 20 (it was 200). `list_event_hooks()` gained optional `status` and `category` parameters, so pass them by keyword.

## Step 5: Review model field changes

These changes affect code that builds models or reads their fields. The 3.x names of the renamed fields, of the removed fields marked \*, and of the two enum values below still work in 4.x with a `DeprecationWarning` (see [Deprecated field names and enum values](#deprecated-field-names-and-enum-values)). Update them before v5.0.0.

- **Renamed fields:**
  - `AvailableActionProvider.url` → `link` (also on `WorkflowAvailableActionProvider`)
  - `DevicePostureCheck.last_update` → `last_updated`
  - `EntitlementTypesInnerAttributes.multivalued` → `multi_valued`
  - `Saml.acs` → the required `acs_urls`. `Saml.groups` items are now `SamlGroupsInner` objects.
  - `SubmissionRequest`/`SubmissionResponse`: `last_updated_by` → `updated_by`
- **Newly required fields.** Building a model without them raises `ValidationError`. An API response that lacks one is still returned, with the field set to `None` (see [Responses that don't match the models](#responses-that-dont-match-the-models)).
  - `AgentAction`: `id`, `parameters`
  - `AppConfig`: `type`
  - `AppServiceAccount`: `password`
  - `AvailableActionProvider`: `link`
  - `BaseEmailServer`: `auth_type`
  - `Parameters`: `action`, `attribute`, `values`
  - `SamlClaimsInner`: `name`, `values`
  - `UserRiskRequest`: `risk_level`
  - `DevicePostureChecksRemediationSettings`: `link`, `message`
  - `WorkflowsValidationDetailProvider`: `code`, `flow_name`, `link`, `message`
- **Removed fields.** The ones marked \* are deprecated attributes in 4.x: reading one returns the value if the API still sends it, and setting one sends it, although the API may ignore it.
  - `ActionProvider.url` \* (also on `WorkflowActionProvider`)
  - `DeviceAssurance.device_posture_checks`
  - `OktaActiveDirectoryGroupProfile`: `group_scope`, `group_type`, `managed_by`, `object_class`, `object_sid` \*
  - `OktaUserGroupProfile.object_class` \*
  - `Scim.auth_mode`
  - `SubmissionRequest`/`SubmissionResponse`: `actions` \*
  - `WorkflowsValidationDetailProvider.result`
- **Tighter validation:**
  - `UserProfile.login` has a maximum length of 100.
  - `AuthorizationServer.audiences` has at most 100 items.
  - `AppInstanceProperty.name` must be 1–1024 characters.
  - `ServiceAccountDetailsOktaUserAccountSub.okta_user_id` must be exactly 20 characters.
- **`GracePeriodExpiry`:** wraps a `datetime` (date-time expiry) or an ISO-8601 duration `str` (`"P7D"`) instead of `ByDateTimeExpiry`/`ByDurationExpiry`.
- **Enums:**
  - `BehaviorRuleType.ANOMALOUS_ASN` is now `NEW_ASN`. The API no longer accepts `ANOMALOUS_ASN`; in 4.x the old name is an alias of `NEW_ASN`.
  - `PolicyPlatformOperatingSystemType.OSX` is replaced by `MACOS`, and `LINUX` and `CHROMEOS` are new. In 4.x `OSX` is an alias of `MACOS`, which is also how the API stores `OSX`.
  - Use `PolicyType.DEVICE_SIGNAL_COLLECTION`.

**Before:**
```python
expiry = models.GracePeriodExpiry(actual_instance=models.ByDurationExpiry("P7D"))
```

**After:**
```python
expiry = models.GracePeriodExpiry(actual_instance="P7D")
```

## Step 6: Replace deprecated APIs (removal in v5.0.0)

These still work in 4.x but emit a `DeprecationWarning`:

| Deprecated | Replacement |
|---|---|
| `OAuth.get_access_token()`, returning `(token, error)` | `OAuth.get_oauth_token()`, returning `(token, token_type, error)` |
| `okta.api_response.OktaAPIResponse` | `okta.api_response.ApiResponse` |
| A legacy string OAuth token in a custom cache | Cache `(token, token_type)` tuples, which the SDK has written since 3.4.0 |
| 3.x names of renamed and removed model fields and enum values ([Step 5](#step-5-review-model-field-changes)) | The 4.x names; see [Deprecated field names and enum values](#deprecated-field-names-and-enum-values) |

**Before:**
```python
token, err = await oauth.get_access_token()
```

**After:**
```python
token, token_type, err = await oauth.get_oauth_token()
```

To find remaining uses, run your tests with `python -W error::DeprecationWarning -m pytest`.

## Step 7: Test thoroughly

Run your test suite against a non-production org. Most upgrade problems surface as `ImportError` (a removed model), `TypeError` (a renamed parameter) or pydantic `ValidationError` (a newly required field).

Also watch for two kinds of warning:
- a `DeprecationWarning` means your code still uses a 3.x name; `-W error::DeprecationWarning` turns each one into an error;
- a `SchemaDriftWarning` means an API response from your org didn't match the models ([Responses that don't match the models](#responses-that-dont-match-the-models)); `-W error::okta.schema_compat.SchemaDriftWarning` turns each one into an error.

## Backward compatibility

Version 4.0.0 keeps three kinds of 3.x code working, so most integrations upgrade without changes beyond Steps 2–5.

### Fields the models don't define are kept and sent

In 3.x, a dict request body, a nested dict passed to a model, and unknown keyword arguments silently lost every field the schema didn't define, including custom user profile attributes. In 4.x those fields are kept on the model and sent:

```python
user, resp, err = await client.create_user(
    body={"profile": {"login": "jane.doe@example.com", "email": "jane.doe@example.com",
                      "firstName": "Jane", "lastName": "Doe", "costCenter": "CC-1"}},  # costCenter is sent
    activate=False,
)
```

Custom attributes returned by the API are in `additional_properties` on `UserProfile` and on the group profiles (`OktaUserGroupProfile`, `OktaActiveDirectoryGroupProfile`), as in 3.x. They can also be read and set as attributes, and a changed value is sent:

```python
user, resp, err = await client.get_user(user_id)
user.profile.costCenter = "CC-2"                  # same as user.profile.additional_properties["costCenter"] = "CC-2"
user.profile.first_name = "Janet"
user, resp, err = await client.replace_user(user_id, models.UpdateUserRequest.from_dict(user.to_dict()))

group, resp, err = await client.get_group(group_id)
print(group.profile.actual_instance.additional_properties.get("costCenter"))
```

**Check your code for:**
- **Keys that 3.x dropped and 4.x sends.** A misspelled or outdated key in a dict body used to be ignored. It is now sent, and the API may reject the request, for example with `Property name 'x' is not defined` on a user profile.
- **Assigning an attribute the model doesn't define** (`profile.customAttr = "x"`) no longer raises `ValidationError`. The value is stored and sent. Assigning a wrong type to a defined field still raises `ValidationError`.

### Responses that don't match the models

The Okta API can return values the SDK models don't expect: a new enum value, a field of a different type, a missing required field, a new polymorphic type, or a oneOf/anyOf value that matches no variant. In 3.x, one such value raised `ValidationError` or `ValueError` and the whole response was lost. Seen on live orgs: `list_applications()` with an OIN password-based (SWA) app, and `list_policy_rules()` with `factorMode: 2FA_If_Possible`.

In 4.x the response is returned:
- **Values that don't match** are kept as raw values in the model's `model_extra`, and `to_dict()` sends them back unchanged.
- **Missing required fields** are `None`.
- **An unknown discriminator value** returns the base model, for example `Policy` for a new policy type.
- **Only the affected object is degraded**; the rest of the response is parsed normally.

Each API call that hits a mismatch emits one `okta.schema_compat.SchemaDriftWarning` listing every mismatched field. To keep customer data out of logs, the warning shows enum-style values only; other values are described by their type:

```
list_policy_rules: the API response didn't match the SDK models in 1 place(s). The response was returned anyway: ...
  AssuranceMethod.factor_mode (JSON "factorMode") = '2FA_If_Possible': Input should be '1FA' or '2FA'
Set strictDeserialization to true in the client configuration to raise an error instead.
```

**Check your code for** fields it assumes are never `None`: a required field the API left out is now `None`, where 3.x raised.

To handle the warning:

```python
import logging
import warnings

from okta.schema_compat import SchemaDriftWarning

logging.captureWarnings(True)                         # route warnings to the "py.warnings" logger
warnings.simplefilter("ignore", SchemaDriftWarning)   # or silence them
```

In a test suite, `filterwarnings = error::okta.schema_compat.SchemaDriftWarning` (pytest) makes any mismatch fail the test.

To keep the 3.x behaviour of raising, set `strictDeserialization` to `true`:
- in the configuration dict: `Client({"orgUrl": ..., "token": ..., "strictDeserialization": True})`;
- in `okta.yaml`: `okta.client.strictDeserialization: true`;
- or with the environment variable `OKTA_CLIENT_STRICTDESERIALIZATION=true`.

Calling `Model.from_dict()` or a model constructor directly is always strict.

### Deprecated field names and enum values

The 3.x names of the fields and enum values that 4.0.0 renamed or removed ([Step 5](#step-5-review-model-field-changes)) still work and emit a `DeprecationWarning` that names the replacement. They are planned for removal in v5.0.0.

| 3.x name | 4.x | What still works |
|---|---|---|
| `AvailableActionProvider.url` | `link` | Old name as a keyword argument, a JSON key in `from_dict()`, and an attribute |
| `DevicePostureCheck.last_update` | `last_updated` | Same |
| `EntitlementTypesInnerAttributes.multivalued` | `multi_valued` | Same |
| `Saml.acs` | `acs_urls` | Same; the `{index, url}` items are converted |
| `SubmissionRequest`/`SubmissionResponse.last_updated_by` | `updated_by` | Same |
| `ActionProvider.url`, `OktaActiveDirectoryGroupProfile` (`group_scope`, `group_type`, `managed_by`, `object_class`, `object_sid`), `OktaUserGroupProfile.object_class`, `SubmissionRequest`/`SubmissionResponse.actions` | Removed | Deprecated attribute: reading it returns the value if the API still sends it; setting it, or passing it as a keyword argument, sends it under its JSON name (the API may ignore it) |
| `PolicyPlatformOperatingSystemType.OSX` | `MACOS` | `OSX` is an alias of `MACOS`, and the string `"OSX"` is accepted |
| `BehaviorRuleType.ANOMALOUS_ASN` | `NEW_ASN` | `ANOMALOUS_ASN` is an alias of `NEW_ASN`, and the string `"ANOMALOUS_ASN"` is accepted |

**Before** (3.x, still works in 4.x with a `DeprecationWarning`):
```python
check = models.DevicePostureCheck(last_update="2025-01-01T00:00:00.000Z")
os_type = models.PolicyPlatformOperatingSystemType.OSX
```

**After:**
```python
check = models.DevicePostureCheck(last_updated="2025-01-01T00:00:00.000Z")
os_type = models.PolicyPlatformOperatingSystemType.MACOS
```

To find every remaining use, run your tests with `python -W error::DeprecationWarning -m pytest`.

---


# Release Notes: Python SDK V3.0.0 - OpenAPI 3.0 Migration

**Date:** 2025-10-25

## Summary

This is a major release of our Python SDK, introducing support for OpenAPI Specification 3.0. This update allows for more robust, flexible, and descriptive API integrations.

**IMPORTANT:** This version introduces significant breaking changes as we are discontinuing support for OpenAPI 2.0 (formerly Swagger). All users will need to update their integration code to accommodate the changes outlined below.

## New Features

Our migration from a legacy Swagger-based generator to the modern OpenAPI Generator unlocks a new level of functionality and developer experience.

  * **Strongly-Typed Data Models:** By integrating Pydantic, all API models now offer robust data validation and type enforcement at runtime, reducing bugs and improving code clarity.
  * **Auto-Generated Documentation:** The SDK now includes a `docs/` directory with comprehensive, automatically generated documentation for all API endpoints and models, ensuring the documentation is always in sync with the code.
  * **Full OpenAPI 3.0 Feature Support:** The SDK now fully supports key OAS 3.0 features, providing a more flexible and powerful integration experience:
      * **Multiple Server Support:** Dynamically switch between server environments (e.g., production, staging).
      * **Enhanced Request Body Support:** Use complex request bodies with multiple media types.
      * **Callback Support:** Handle asynchronous operations.

## Improvements

This architectural overhaul provides significant long-term benefits for the stability and usability of the SDK.

  * **Faster, More Frequent Updates:** By adopting the `openapi-generator` and a centralized API specification (`management.yaml`), we can now update the SDK much more frequently. This ensures the SDK remains in close alignment with our production APIs, giving you faster access to new features.
  * **Enhanced Developer Experience:** Stricter typing with Pydantic provides better IDE support, including more accurate autocompletion and inline error checking, making development faster and more efficient.
  * **Improved Code & API Consistency:** The SDK's code is now a direct, machine-readable translation of the official API spec. This guarantees that function names, models, and parameters are always consistent with the API documentation.
  * **Robust Error Handling:** With a wider range of specific exception classes, you can now write more precise error-handling logic to manage different failure scenarios.

## Breaking Changes

This release introduces fundamental changes to the SDK's architecture, dependencies, and project structure. Please review the following points carefully to migrate your application.

1.  **Core Dependencies: Pydantic & Typing**
    The SDK now leverages the Pydantic and `typing` libraries to enforce stricter data type binding for function parameters and return types. This improves code reliability and provides a better developer experience with more explicit type checking.
2.  **Model Class Implementation**
    Model classes have been refactored to use Pydantic's `BaseModel` instead of the previous `OktaObject`.
      * **Inheritance:** Models now inherit from `pydantic.BaseModel`.
      * **Initialization:** The `__init__` method for value assignment has been removed. Model properties are now declared directly in the class with expected data types, making them required or optional and allowing default values. This ensures type validation upon object creation.
      * **New Methods:** Models now include several new utility methods for data handling: `to_str()`, `to_json()`, `from_json()`, `to_dict()`, and `from_dict()`.
3.  **Directory and File Structure**
    The project's directory structure has been significantly reorganized.
      * **API Directory (`okta/api`):**
          * Previous: API endpoint files were located in `okta/resource_clients/`.
          * Current: All feature API files are now located in the `okta/api/` directory.
      * **OpenAPI Generation Directory (`openapi/`):**
          * **Generator Tool:** We have migrated from `okta-sdk-generator` to the standard `openapi-generator`.
          * **Templating:** Templates now use Mustache instead of Handlebars.
          * **Configuration (`config.yaml`):** A new `config.yaml` file controls the SDK generation process. It defines:
              * `packageName`: The directory name under which the SDK will be generated.
              * `outputDir`: The path in your repo where the package will be generated.
              * `templateDir`: The path to the template directory location.
              * `files`: Details about custom code templates and their corresponding output Python filenames.
              * `modelPackage`: The name for your models directory.
              * `apiPackage`: The name for your APIs directory.
              * `additionalProperties`: A section to declare custom data objects which can be used in Mustache templates.
          * **Spec File (`management.yaml`):** This new file contains all API definitions, schemas, and properties used by `openapi-generator`.
          * **Tool Versioning (`openapitools.json`):** Replaces `package.json` for managing the `openapi-generator` version.
          * **Generation Scripts:**
              * `regen.sh` has been replaced by `generate.sh`, which now orchestrates the `openapi-generator`.
              * `update_config.py`: A Python script to generate pre-processing custom data objects, append them to `config.yaml`, and make them available for use in Mustache templates.
      * **Test Directory (`tests/`):**
          * Existing integration tests have been fixed and updated.
          * New integration tests have been added to provide coverage for the new API files.
          * Unit tests have been temporarily removed and will be reintroduced in future updates.
      * **New Docs Directory (`docs/`):**
          * This new directory contains comprehensive documentation for all model schemas and APIs generated by the `management.yaml` specification.
4.  **API File Logic**
    The internal logic and structure of API endpoint files have been standardized.
      * **Function Naming:** Function names are now generated directly from the `operationId` in the `management.yaml` spec (e.g., `operationId: createApplication` becomes `def create_application(...)`).
      * **Serialization:** Each API operation now has a corresponding `serialize` function responsible for validating and processing all input parameters.
      * **Execution Flow:** The flow within each API operation function is now as follows:
        1.  A `response_type` dictionary is declared to map status codes to return types.
        2.  The `serialize` function is called to parse inputs and return request components (`method`, `url`, `header_params`, etc.).
        3.  A `request` object is created via `request_executor.create_request`.
        4.  The API is called via `request_executor.execute`.
        5.  The response is processed:
              * If the response is empty or the status code is 204, it will return (`None`, `response`, `None`).
              * If an error is present, the error is returned.
              * Otherwise, the response is converted using the `RESTResponse` class and then deserialized via the API client's `response_deserialize` method.
5.  **API Client (`api_client.py`)**
    The `api_client.py` module has expanded responsibilities beyond being a simple base class.
      * **Initialization:** The `__init__` method now accepts a configuration object and sets up parameters for API calls (e.g., Authorization, private key, org URL).
      * **Parameter Serialization (`param_serialize`):** A new method that validates and assembles all parts of a request, including URL, path/query params, headers, body, and authentication settings. It has supporting methods such as `update_params_for_auth`, `_apply_auth_params`, `parameters_to_tuples`, and `parameters_to_url_query`.
      * **Response Deserialization (`response_deserialize`):** A new method for formatting and handling the API response. It has supporting methods such as `deserialize`, `__deserialize_object`, and `__deserialize_model`.
6.  **Exception Handling (`exceptions/`)**
    The `exceptions.py` file has been expanded to include a wider range of specific exceptions, such as `OpenApi Exception`, `ApiTypeError`, and `ApiValueError`, in addition to the existing `OktaAPIException`.
7.  **New and Modified Modules**
      * **`configuration.py` (New):** This new file defines a `Configuration` class that holds all configuration parameters, which is initialized and used by the `api_client`.
      * **`rest.py` (New):** This module introduces the `RESTResponse` class, used to wrap raw API responses into a standardized object before final processing.
      * **`request_executor.py` (Modified):** The `execute` method now returns the raw `response`, `response_body`, and `error`, as response formatting is now handled by the `api_client`'s `response_deserialize` method.
          * Previous: `return (OktaAPIResponse (...), error)`
          * New: `return response, response_body, error`
      * **`client.py` (Modified):** No major logical changes. It still handles configuration setup and `request_executor` initialization. It now calls `super().__init__` to pass the configuration object to the `api_client` base class.
      * **`api_response.py` (Deprecated):** The `OktaAPIResponse` class is no longer used for response handling. The file is kept for backward compatibility purposes if users wish to reintegrate it manually.

## Migration Guide

We recommend the following step-by-step process for a smooth migration.

### Step 1: Update SDK Version

First, update your `requirements.txt` or `pyproject.toml` to use the new SDK version:

```python
okta-sdk-python>=3.0.0
```

### Step 2: No change to how client initialization process.

### Step 3: Update Your Import Paths

Due to the directory structure changes, you will need to update your import statements.

  * API clients are now in `okta.api` (e.g., `from okta.api.user_api import UserApi`).
  * Models are now in `okta.models` (e.g., `from okta.models.user import User`).

### Step 4: Refactor Model Usage

Models are now Pydantic `BaseModel` objects and are instantiated with keyword arguments instead of an `__init__` method.

**Before:**

```python
# Old OktaObject model
user_profile = { "firstName": "John", "lastName": "Doe" }
new_user = User(profile=user_profile)
```

**After:**

```python
# New Pydantic model
from okta import UserProfile, PasswordCredential, \
CreateUserRequest, UserNextLogin

# Instantiate nested models directly with keyword arguments
profile = UserProfile(firstName="John", lastName="Doe")
create_request = CreateUserRequest(**{"profile":profile})
```

### Step 5: Refactor API Method Calls

This is the most significant change. Function names are now based on the `operationId` from the API spec, and parameters (especially request bodies) are passed as typed model objects.

**Before:**

```python
# Old method name and dictionary-based body
user_profile = { "firstName": "John", "lastName": "Doe" }
created_user, response, error await client.create_user(
    {"profile": user_profile}, activate=True
)
```

**After:**

```python
# New operationId-based method name and Pydantic model for the body
from okta.api.user_api import UserApi
from okta import UserProfile, PasswordCredential, \
CreateUserRequest, UserNextLogin

user_api = UserApi(client.api_client)
profile = UserProfile(firstName="John", lastName="Doe")
create_request = CreateUserRequest(**{"profile":profile})
# Call the new method with the typed request object
created_user await user_api.create_user(
    create_user_request=create_request, activate=True
)
```

### Step 6: Update Exception Handling

Review your `try...except` blocks to catch the new, more specific exceptions for better error handling.

**Before:**

```python
from okta.exceptions import OktaAPIException

try:
    # API call
except OktaAPIException as e:
    print(e)
```

**After:**

```python
from okta.exceptions.exceptions import ApiValueError, ApiException

try:
    #API call
except ApiValueError as e:
    print(f"Validation Error: {e}")
except ApiException as e:
    print(f"Generic API Error: {e}")
```

### Step 7: Test Thoroughly

Finally, execute your test suite against a non-production environment. Pay close attention to `ApiValueError` exceptions, as they will indicate where data types or required fields in your models do not match the new, stricter validation rules.

## Example: Create a User

**Before:**

```python
from okta.client import Client as OktaClient

config = {
    'orgUrl': 'https://{your_org}.okta.com',
    'token': 'YOUR_API_TOKEN',
}

async def main():
    client = OktaClient()
    # create user with custom attribute
    body = {
        "profile": {
            "firstName": "John",
            "lastName": "Smith",
            "email": "jsmith@matrix.com",
            "login": "jsmith@matrix.com",
            "customAttr": "custom value"
        },
        "credentials": {
            "password": { "value": "Knock knock*neo*111" }
        }
    }
    result = await client.create_user(body)

    #create user without custom attribute
    body = {
        "profile": {
            "firstName": "Neo",
            "lastName": "Anderson",
            "email": "nanderson@matrix.com",
            "login": "nanderson@matrix.com"
        },
        "credentials": {
            "password": { "value": "Knock*knock*neo*111" }
        }
    }
    result = await client.create_user(body)

    users, resp, err await client.list_users()
    for user in users:
        print(user.profile.first_name, user.profile.last_name)
        try:
            print(user.profile.customAttr)
        except:
            print('User has no customAttr')

loop = asyncio.get_event_loop()
loop.run_until_complete(main())
```

**After:**

```python
import asyncio
from okta import UserProfile, PasswordCredential, \
CreateUserRequest, UserNextLogin, UserCredentials
from okta.client import Client as OktaClient

config = {
    'orgUrl': 'https://{your_org}.okta.com',
    'token': 'YOUR_API_TOKEN',
}
okta_client = OktaClient(config)

user_config = {
    "firstName": "Sample12",
    "lastName": "Sample12",
    "email": "sample12.sample12@example.com",
    "login": "sample12.sample12@example.com",
    "mobilePhone": "555-415-1337"
}
user_profile = UserProfile(**user_config)

password_value = {
    "value": "Knock knock*neo*111"
}
password_credential = PasswordCredential(**password_value)

user_credentials = {
    "password": password_credential
}
user_credentials = UserCredentials(**user_credentials)

create_user_request = {
    "profile": user_profile,
    "credentials": user_credentials,
}
user_request = CreateUserRequest(**create_user_request)

async def users():
    next_login = UserNextLogin(UserNextLogin.CHANGEPASSWORD)
    app, resp, err = await okta_client.create_user(user_request,
                                                   activate=True, provider=False, next_login=next_login)
    print("The response of ApplicationApi->create_application:\n")
    print(app)
    print(resp, err)

    users, resp, err = await okta_client.list_users()
    for user in users:
        print(user.profile.first_name, user.profile.last_name)
        try:
            print(user.profile.customAttr)
        except:
            print('User has no customAttr')
```