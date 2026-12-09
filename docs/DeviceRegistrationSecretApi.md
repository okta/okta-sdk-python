# okta.DeviceRegistrationSecretApi

All URIs are relative to *https://subdomain.okta.com*

Method | HTTP request | Description
------------- | ------------- | -------------
[**create_device_registration_secret**](DeviceRegistrationSecretApi.md#create_device_registration_secret) | **POST** /device-identity/api/v1/registration-secrets | Create a device registration secret
[**delete_device_registration_secret**](DeviceRegistrationSecretApi.md#delete_device_registration_secret) | **DELETE** /device-identity/api/v1/registration-secrets/{registrationSecretId} | Delete a device registration secret
[**get_device_registration_secret**](DeviceRegistrationSecretApi.md#get_device_registration_secret) | **GET** /device-identity/api/v1/registration-secrets/{registrationSecretId} | Retrieve a device registration secret
[**list_device_registration_secrets**](DeviceRegistrationSecretApi.md#list_device_registration_secrets) | **GET** /device-identity/api/v1/registration-secrets | List all device registration secrets
[**replace_device_registration_secret**](DeviceRegistrationSecretApi.md#replace_device_registration_secret) | **PUT** /device-identity/api/v1/registration-secrets/{registrationSecretId} | Replace a device registration secret


# **create_device_registration_secret**
> DeviceRegistrationSecretResponseWithSecret create_device_registration_secret(device_registration_secret_request)

Create a device registration secret

Creates a new device registration secret. The server generates a cryptographically random 32-byte (256-bit) secret using a CSPRNG — matching the HMAC-SHA256 recommended key size.  The secret value (`secretValue`) is returned **only once** in the `200` response and can never be retrieved again. The admin must copy the secret and configure it in the MDM immediately after creation.  Each secret's `id` is referenced by the [Pre-register devices](/openapi/okta-management/management/tags/devicepreregistration/other/adddevicepreregistrations) API's `registrationSecretId` field. 

### Example

* Api Key Authentication (apiToken):
* OAuth Authentication (oauth2):

```python
import okta
from okta.models.device_registration_secret_request import DeviceRegistrationSecretRequest
from okta.models.device_registration_secret_response_with_secret import DeviceRegistrationSecretResponseWithSecret
from okta.rest import ApiException
from pprint import pprint

# Defining the host is optional and defaults to https://subdomain.okta.com
# See configuration.py for a list of all supported configuration parameters.
configuration = okta.Configuration(
    host = "https://subdomain.okta.com"
)

# The client must configure the authentication and authorization parameters
# in accordance with the API server security policy.
# Examples for each auth method are provided below, use the example that
# satisfies your auth use case.

# Configure API key authorization: apiToken
configuration.api_key['apiToken'] = os.environ["API_KEY"]

# Uncomment below to setup prefix (e.g. Bearer) for API key, if needed
# configuration.api_key_prefix['apiToken'] = 'Bearer'

configuration.access_token = os.environ["ACCESS_TOKEN"]

# Enter a context with an instance of the API client
with okta.ApiClient(configuration) as api_client:
    # Create an instance of the API class
    api_instance = okta.DeviceRegistrationSecretApi(api_client)
    device_registration_secret_request = okta.DeviceRegistrationSecretRequest() # DeviceRegistrationSecretRequest | 

    try:
        # Create a device registration secret
        api_response = api_instance.create_device_registration_secret(device_registration_secret_request)
        print("The response of DeviceRegistrationSecretApi->create_device_registration_secret:\n")
        pprint(api_response)
    except Exception as e:
        print("Exception when calling DeviceRegistrationSecretApi->create_device_registration_secret: %s\n" % e)
```



### Parameters


Name | Type | Description  | Notes
------------- | ------------- | ------------- | -------------
 **device_registration_secret_request** | [**DeviceRegistrationSecretRequest**](DeviceRegistrationSecretRequest.md)|  | 

### Return type

[**DeviceRegistrationSecretResponseWithSecret**](DeviceRegistrationSecretResponseWithSecret.md)

### Authorization

[apiToken](../README.md#apiToken), [oauth2](../README.md#oauth2)

### HTTP request headers

 - **Content-Type**: application/json
 - **Accept**: application/json

### HTTP response details

| Status code | Description | Response headers |
|-------------|-------------|------------------|
**200** | OK |  -  |
**400** | Bad Request |  -  |
**401** | Unauthorized |  -  |
**403** | Forbidden |  -  |
**429** | Too Many Requests |  -  |

[[Back to top]](#) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to Model list]](../README.md#documentation-for-models) [[Back to README]](../README.md)

# **delete_device_registration_secret**
> delete_device_registration_secret(registration_secret_id)

Delete a device registration secret

Deletes a registration secret by `registrationSecretId`.  Deletion fails with `409 Conflict` if any `PENDING` pre-registration grants reference this secret, because those devices can still use it to register. `CONSUMED` grants don't block deletion.  To rotate a secret, create a new one and keep the old secret `ACTIVE` while MDM configurations are updated. Once migration is complete, set the old secret to `INACTIVE` via PUT. An `INACTIVE` secret can't be used for device registration — any token request presenting a client assertion signed with an inactive secret is rejected. Setting a secret to `INACTIVE` (rather than deleting it) allows swift rollback: the admin can reactivate the secret via PUT without needing to regenerate and redistribute a new value. 

### Example

* Api Key Authentication (apiToken):
* OAuth Authentication (oauth2):

```python
import okta
from okta.rest import ApiException
from pprint import pprint

# Defining the host is optional and defaults to https://subdomain.okta.com
# See configuration.py for a list of all supported configuration parameters.
configuration = okta.Configuration(
    host = "https://subdomain.okta.com"
)

# The client must configure the authentication and authorization parameters
# in accordance with the API server security policy.
# Examples for each auth method are provided below, use the example that
# satisfies your auth use case.

# Configure API key authorization: apiToken
configuration.api_key['apiToken'] = os.environ["API_KEY"]

# Uncomment below to setup prefix (e.g. Bearer) for API key, if needed
# configuration.api_key_prefix['apiToken'] = 'Bearer'

configuration.access_token = os.environ["ACCESS_TOKEN"]

# Enter a context with an instance of the API client
with okta.ApiClient(configuration) as api_client:
    # Create an instance of the API class
    api_instance = okta.DeviceRegistrationSecretApi(api_client)
    registration_secret_id = 'drs1a2b3c4d5e6f7g8h9' # str | The ID of the device registration secret

    try:
        # Delete a device registration secret
        api_instance.delete_device_registration_secret(registration_secret_id)
    except Exception as e:
        print("Exception when calling DeviceRegistrationSecretApi->delete_device_registration_secret: %s\n" % e)
```



### Parameters


Name | Type | Description  | Notes
------------- | ------------- | ------------- | -------------
 **registration_secret_id** | **str**| The ID of the device registration secret | 

### Return type

void (empty response body)

### Authorization

[apiToken](../README.md#apiToken), [oauth2](../README.md#oauth2)

### HTTP request headers

 - **Content-Type**: Not defined
 - **Accept**: application/json

### HTTP response details

| Status code | Description | Response headers |
|-------------|-------------|------------------|
**204** | No Content |  -  |
**401** | Unauthorized |  -  |
**403** | Forbidden |  -  |
**404** | Not Found |  -  |
**409** | Conflict |  -  |
**429** | Too Many Requests |  -  |

[[Back to top]](#) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to Model list]](../README.md#documentation-for-models) [[Back to README]](../README.md)

# **get_device_registration_secret**
> DeviceRegistrationSecretResponse get_device_registration_secret(registration_secret_id)

Retrieve a device registration secret

Retrieves a single device registration secret by `registrationSecretId`. The secret value is never included. 

### Example

* Api Key Authentication (apiToken):
* OAuth Authentication (oauth2):

```python
import okta
from okta.models.device_registration_secret_response import DeviceRegistrationSecretResponse
from okta.rest import ApiException
from pprint import pprint

# Defining the host is optional and defaults to https://subdomain.okta.com
# See configuration.py for a list of all supported configuration parameters.
configuration = okta.Configuration(
    host = "https://subdomain.okta.com"
)

# The client must configure the authentication and authorization parameters
# in accordance with the API server security policy.
# Examples for each auth method are provided below, use the example that
# satisfies your auth use case.

# Configure API key authorization: apiToken
configuration.api_key['apiToken'] = os.environ["API_KEY"]

# Uncomment below to setup prefix (e.g. Bearer) for API key, if needed
# configuration.api_key_prefix['apiToken'] = 'Bearer'

configuration.access_token = os.environ["ACCESS_TOKEN"]

# Enter a context with an instance of the API client
with okta.ApiClient(configuration) as api_client:
    # Create an instance of the API class
    api_instance = okta.DeviceRegistrationSecretApi(api_client)
    registration_secret_id = 'drs1a2b3c4d5e6f7g8h9' # str | The ID of the device registration secret

    try:
        # Retrieve a device registration secret
        api_response = api_instance.get_device_registration_secret(registration_secret_id)
        print("The response of DeviceRegistrationSecretApi->get_device_registration_secret:\n")
        pprint(api_response)
    except Exception as e:
        print("Exception when calling DeviceRegistrationSecretApi->get_device_registration_secret: %s\n" % e)
```



### Parameters


Name | Type | Description  | Notes
------------- | ------------- | ------------- | -------------
 **registration_secret_id** | **str**| The ID of the device registration secret | 

### Return type

[**DeviceRegistrationSecretResponse**](DeviceRegistrationSecretResponse.md)

### Authorization

[apiToken](../README.md#apiToken), [oauth2](../README.md#oauth2)

### HTTP request headers

 - **Content-Type**: Not defined
 - **Accept**: application/json

### HTTP response details

| Status code | Description | Response headers |
|-------------|-------------|------------------|
**200** | OK |  -  |
**401** | Unauthorized |  -  |
**403** | Forbidden |  -  |
**404** | Not Found |  -  |
**429** | Too Many Requests |  -  |

[[Back to top]](#) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to Model list]](../README.md#documentation-for-models) [[Back to README]](../README.md)

# **list_device_registration_secrets**
> List[DeviceRegistrationSecretResponse] list_device_registration_secrets()

List all device registration secrets

Lists all registration secrets for the org. The secret value is never included — only metadata.  `registrationCount` is the number of pre-registration grants that currently use each secret.  This endpoint isn't paginated — orgs are expected to have a small number of secrets. 

### Example

* Api Key Authentication (apiToken):
* OAuth Authentication (oauth2):

```python
import okta
from okta.models.device_registration_secret_response import DeviceRegistrationSecretResponse
from okta.rest import ApiException
from pprint import pprint

# Defining the host is optional and defaults to https://subdomain.okta.com
# See configuration.py for a list of all supported configuration parameters.
configuration = okta.Configuration(
    host = "https://subdomain.okta.com"
)

# The client must configure the authentication and authorization parameters
# in accordance with the API server security policy.
# Examples for each auth method are provided below, use the example that
# satisfies your auth use case.

# Configure API key authorization: apiToken
configuration.api_key['apiToken'] = os.environ["API_KEY"]

# Uncomment below to setup prefix (e.g. Bearer) for API key, if needed
# configuration.api_key_prefix['apiToken'] = 'Bearer'

configuration.access_token = os.environ["ACCESS_TOKEN"]

# Enter a context with an instance of the API client
with okta.ApiClient(configuration) as api_client:
    # Create an instance of the API class
    api_instance = okta.DeviceRegistrationSecretApi(api_client)

    try:
        # List all device registration secrets
        api_response = api_instance.list_device_registration_secrets()
        print("The response of DeviceRegistrationSecretApi->list_device_registration_secrets:\n")
        pprint(api_response)
    except Exception as e:
        print("Exception when calling DeviceRegistrationSecretApi->list_device_registration_secrets: %s\n" % e)
```



### Parameters

This endpoint does not need any parameter.

### Return type

[**List[DeviceRegistrationSecretResponse]**](DeviceRegistrationSecretResponse.md)

### Authorization

[apiToken](../README.md#apiToken), [oauth2](../README.md#oauth2)

### HTTP request headers

 - **Content-Type**: Not defined
 - **Accept**: application/json

### HTTP response details

| Status code | Description | Response headers |
|-------------|-------------|------------------|
**200** | OK |  -  |
**401** | Unauthorized |  -  |
**403** | Forbidden |  -  |
**429** | Too Many Requests |  -  |

[[Back to top]](#) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to Model list]](../README.md#documentation-for-models) [[Back to README]](../README.md)

# **replace_device_registration_secret**
> DeviceRegistrationSecretResponse replace_device_registration_secret(registration_secret_id, device_registration_secret_update_request)

Replace a device registration secret

Replaces metadata for a registration secret — `description`, `status`, and `maxRegistrations`. Only the properties in the request body are changed. Omitted or empty properties keep their current values.  The secret value can't be changed. To rotate a secret, create a new one and migrate devices.  Setting a secret to `INACTIVE` prevents it from being used for device registration but allows swift rollback — the admin can reactivate the secret via PUT without needing to regenerate and redistribute a new value.  `maxRegistrations` may be raised or lowered. Lowering below the current `registrationCount` is allowed and blocks new pre-registrations with this secret until the count drops below the cap. 

### Example

* Api Key Authentication (apiToken):
* OAuth Authentication (oauth2):

```python
import okta
from okta.models.device_registration_secret_response import DeviceRegistrationSecretResponse
from okta.models.device_registration_secret_update_request import DeviceRegistrationSecretUpdateRequest
from okta.rest import ApiException
from pprint import pprint

# Defining the host is optional and defaults to https://subdomain.okta.com
# See configuration.py for a list of all supported configuration parameters.
configuration = okta.Configuration(
    host = "https://subdomain.okta.com"
)

# The client must configure the authentication and authorization parameters
# in accordance with the API server security policy.
# Examples for each auth method are provided below, use the example that
# satisfies your auth use case.

# Configure API key authorization: apiToken
configuration.api_key['apiToken'] = os.environ["API_KEY"]

# Uncomment below to setup prefix (e.g. Bearer) for API key, if needed
# configuration.api_key_prefix['apiToken'] = 'Bearer'

configuration.access_token = os.environ["ACCESS_TOKEN"]

# Enter a context with an instance of the API client
with okta.ApiClient(configuration) as api_client:
    # Create an instance of the API class
    api_instance = okta.DeviceRegistrationSecretApi(api_client)
    registration_secret_id = 'drs1a2b3c4d5e6f7g8h9' # str | The ID of the device registration secret
    device_registration_secret_update_request = okta.DeviceRegistrationSecretUpdateRequest() # DeviceRegistrationSecretUpdateRequest | 

    try:
        # Replace a device registration secret
        api_response = api_instance.replace_device_registration_secret(registration_secret_id, device_registration_secret_update_request)
        print("The response of DeviceRegistrationSecretApi->replace_device_registration_secret:\n")
        pprint(api_response)
    except Exception as e:
        print("Exception when calling DeviceRegistrationSecretApi->replace_device_registration_secret: %s\n" % e)
```



### Parameters


Name | Type | Description  | Notes
------------- | ------------- | ------------- | -------------
 **registration_secret_id** | **str**| The ID of the device registration secret | 
 **device_registration_secret_update_request** | [**DeviceRegistrationSecretUpdateRequest**](DeviceRegistrationSecretUpdateRequest.md)|  | 

### Return type

[**DeviceRegistrationSecretResponse**](DeviceRegistrationSecretResponse.md)

### Authorization

[apiToken](../README.md#apiToken), [oauth2](../README.md#oauth2)

### HTTP request headers

 - **Content-Type**: application/json
 - **Accept**: application/json

### HTTP response details

| Status code | Description | Response headers |
|-------------|-------------|------------------|
**200** | OK |  -  |
**400** | Bad Request |  -  |
**401** | Unauthorized |  -  |
**403** | Forbidden |  -  |
**404** | Not Found |  -  |
**429** | Too Many Requests |  -  |

[[Back to top]](#) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to Model list]](../README.md#documentation-for-models) [[Back to README]](../README.md)

