# okta.DevicePreRegistrationApi

All URIs are relative to *https://subdomain.okta.com*

Method | HTTP request | Description
------------- | ------------- | -------------
[**add_device_pre_registrations**](DevicePreRegistrationApi.md#add_device_pre_registrations) | **POST** /device-identity/api/v1/registration-grants | Add multiple devices for pre-registration
[**list_pre_registered_devices**](DevicePreRegistrationApi.md#list_pre_registered_devices) | **GET** /device-identity/api/v1/registration-grants | List all registration grants


# **add_device_pre_registrations**
> List[PreRegisteredDeviceResponse] add_device_pre_registrations(device_pre_registration_request)

Add multiple devices for pre-registration

Adds one or more devices for pre-registration before MDM enrollment occurs.  The request body is a JSON array of device info objects (maximum 1000 entries per request). Each entry must include a `serialNumber`, `platform`, and one registration grant that references an active registration secret, and can include a `displayName`.  **Server behavior per entry:** **Device lookup** — search for an existing device record by `serialNumber` + `platform`.  - No match: create a new device record, returned as `PENDING_REGISTRATION` (response `action` = `CREATED`).  - Match: add the grant to the device record (response `action` = `UPDATED`), or reject the entry if the device's status doesn't allow it.  **Display name** — a new device is named `displayName`, or its `serialNumber` if `displayName` is omitted. A matched device is renamed to `displayName` if it's given, and keeps its name otherwise.  A matched device in `CREATED`, `IMPORTED`, or `PENDING_REGISTRATION` status is set to `PENDING_REGISTRATION`. A matched `ACTIVE` device stays `ACTIVE`, unless it has already completed registration via `/idp/v2/device/register`, in which case the entry is rejected. `SUSPENDED` and `DEACTIVATED` devices are rejected.  **Batch error semantics — validate-all.** The server validates every entry in the batch and collects all errors. If any entries fail, the entire request is rejected — no partial writes — and the response contains every error in `errorCauses[]` so the caller can fix all issues in a single round-trip.  **Grant lifecycle:** Each registration grant starts as `PENDING` and becomes `CONSUMED` when the device completes registration via `/idp/v2/device/register`, and `consumedAt` is recorded. 

### Example

* Api Key Authentication (apiToken):
* OAuth Authentication (oauth2):

```python
import okta
from okta.models.device_pre_registration_entry import DevicePreRegistrationEntry
from okta.models.pre_registered_device_response import PreRegisteredDeviceResponse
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
    api_instance = okta.DevicePreRegistrationApi(api_client)
    device_pre_registration_request = [okta.DevicePreRegistrationEntry()] # List[DevicePreRegistrationEntry] | 

    try:
        # Add multiple devices for pre-registration
        api_response = api_instance.add_device_pre_registrations(device_pre_registration_request)
        print("The response of DevicePreRegistrationApi->add_device_pre_registrations:\n")
        pprint(api_response)
    except Exception as e:
        print("Exception when calling DevicePreRegistrationApi->add_device_pre_registrations: %s\n" % e)
```



### Parameters


Name | Type | Description  | Notes
------------- | ------------- | ------------- | -------------
 **device_pre_registration_request** | [**List[DevicePreRegistrationEntry]**](DevicePreRegistrationEntry.md)|  | 

### Return type

[**List[PreRegisteredDeviceResponse]**](PreRegisteredDeviceResponse.md)

### Authorization

[apiToken](../README.md#apiToken), [oauth2](../README.md#oauth2)

### HTTP request headers

 - **Content-Type**: application/json
 - **Accept**: application/json

### HTTP response details

| Status code | Description | Response headers |
|-------------|-------------|------------------|
**201** | Created |  -  |
**400** | Bad Request. The server validates every entry in the batch. If any entries fail, the entire request is rejected (no partial writes) and all errors are returned in &#x60;errorCauses[]&#x60;.  |  -  |
**401** | Unauthorized |  -  |
**403** | Forbidden |  -  |
**429** | Too Many Requests |  -  |

[[Back to top]](#) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to Model list]](../README.md#documentation-for-models) [[Back to README]](../README.md)

# **list_pre_registered_devices**
> List[PreRegisteredDeviceListResponse] list_pre_registered_devices(serial_number=serial_number, platform=platform, registration_secret_id=registration_secret_id, status=status, after=after, limit=limit)

List all registration grants

Lists registration grants, one entry per grant, with the ID and links of the device that holds each grant. Supports cursor pagination via `Link` header with `rel=\"next\"` (per RFC 8288).  Without `status`, grants in every status are returned. Use `?status=PENDING` for the queue of pre-registrations not yet completed. 

### Example

* Api Key Authentication (apiToken):
* OAuth Authentication (oauth2):

```python
import okta
from okta.models.pre_registered_device_list_response import PreRegisteredDeviceListResponse
from okta.models.pre_registration_platform import PreRegistrationPlatform
from okta.models.registration_grant_status_filter import RegistrationGrantStatusFilter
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
    api_instance = okta.DevicePreRegistrationApi(api_client)
    serial_number = 'DNQJQ4GFF1GH' # str | Filter by device serial number (optional)
    platform = okta.PreRegistrationPlatform() # PreRegistrationPlatform | Filter by device platform (optional)
    registration_secret_id = 'drs1a2b3c4d5e6f7g8h9' # str | Filter by registration secret ID (optional)
    status = okta.RegistrationGrantStatusFilter() # RegistrationGrantStatusFilter | Filter by grant status. The filter applies to the grant, not the device, so devices whose own status is `ACTIVE` are included. (optional)
    after = 'after_example' # str | The cursor to use for pagination. It is an opaque string that specifies your current location in the list and is obtained from the `Link` response header. See [Pagination](/#pagination). (optional)
    limit = 200 # int | A limit on the number of objects to return. A value of `0` or less returns the default. (optional) (default to 200)

    try:
        # List all registration grants
        api_response = api_instance.list_pre_registered_devices(serial_number=serial_number, platform=platform, registration_secret_id=registration_secret_id, status=status, after=after, limit=limit)
        print("The response of DevicePreRegistrationApi->list_pre_registered_devices:\n")
        pprint(api_response)
    except Exception as e:
        print("Exception when calling DevicePreRegistrationApi->list_pre_registered_devices: %s\n" % e)
```



### Parameters


Name | Type | Description  | Notes
------------- | ------------- | ------------- | -------------
 **serial_number** | **str**| Filter by device serial number | [optional] 
 **platform** | [**PreRegistrationPlatform**](.md)| Filter by device platform | [optional] 
 **registration_secret_id** | **str**| Filter by registration secret ID | [optional] 
 **status** | [**RegistrationGrantStatusFilter**](.md)| Filter by grant status. The filter applies to the grant, not the device, so devices whose own status is &#x60;ACTIVE&#x60; are included. | [optional] 
 **after** | **str**| The cursor to use for pagination. It is an opaque string that specifies your current location in the list and is obtained from the &#x60;Link&#x60; response header. See [Pagination](/#pagination). | [optional] 
 **limit** | **int**| A limit on the number of objects to return. A value of &#x60;0&#x60; or less returns the default. | [optional] [default to 200]

### Return type

[**List[PreRegisteredDeviceListResponse]**](PreRegisteredDeviceListResponse.md)

### Authorization

[apiToken](../README.md#apiToken), [oauth2](../README.md#oauth2)

### HTTP request headers

 - **Content-Type**: Not defined
 - **Accept**: application/json

### HTTP response details

| Status code | Description | Response headers |
|-------------|-------------|------------------|
**200** | OK |  * Link - Link header containing pagination URLs (per [RFC 8288](https://www.rfc-editor.org/info/rfc8288/)). Always includes &#x60;rel&#x3D;\&quot;self\&quot;&#x60; for the requested page. Includes &#x60;rel&#x3D;\&quot;next\&quot;&#x60; when more results are available, with the same filters, and &#x60;after&#x60; set to the cursor.  &#x60;rel&#x3D;\&quot;next\&quot;&#x60; is omitted on the last page. Each link is sent as its own &#x60;Link&#x60; header, with a path relative to the org URL, and filter values are URL-encoded.  <br>  |
**400** | Bad Request |  -  |
**401** | Unauthorized |  -  |
**403** | Forbidden |  -  |
**429** | Too Many Requests |  -  |

[[Back to top]](#) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to Model list]](../README.md#documentation-for-models) [[Back to README]](../README.md)

