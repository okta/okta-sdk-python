# okta.AuthenticatorGroupApi

All URIs are relative to *https://subdomain.okta.com*

Method | HTTP request | Description
------------- | ------------- | -------------
[**create_authenticator_group**](AuthenticatorGroupApi.md#create_authenticator_group) | **POST** /api/v1/authenticator-groups | Create an authenticator group
[**delete_authenticator_group**](AuthenticatorGroupApi.md#delete_authenticator_group) | **DELETE** /api/v1/authenticator-groups/{groupId} | Delete an authenticator group
[**get_authenticator_group**](AuthenticatorGroupApi.md#get_authenticator_group) | **GET** /api/v1/authenticator-groups/{groupId} | Retrieve an authenticator group
[**list_authenticator_groups**](AuthenticatorGroupApi.md#list_authenticator_groups) | **GET** /api/v1/authenticator-groups | List all authenticator groups
[**replace_authenticator_group**](AuthenticatorGroupApi.md#replace_authenticator_group) | **PUT** /api/v1/authenticator-groups/{groupId} | Replace an authenticator group


# **create_authenticator_group**
> AuthenticatorGroup create_authenticator_group(authenticator_group_request)

Create an authenticator group

Creates a new authenticator group.   An authenticator enrollment policy references the group to set how many of the group's authenticators that users must enroll.

### Example

* Api Key Authentication (apiToken):
* OAuth Authentication (oauth2):

```python
import okta
from okta.models.authenticator_group import AuthenticatorGroup
from okta.models.authenticator_group_request import AuthenticatorGroupRequest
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
    api_instance = okta.AuthenticatorGroupApi(api_client)
    authenticator_group_request = okta.AuthenticatorGroupRequest() # AuthenticatorGroupRequest | 

    try:
        # Create an authenticator group
        api_response = api_instance.create_authenticator_group(authenticator_group_request)
        print("The response of AuthenticatorGroupApi->create_authenticator_group:\n")
        pprint(api_response)
    except Exception as e:
        print("Exception when calling AuthenticatorGroupApi->create_authenticator_group: %s\n" % e)
```



### Parameters


Name | Type | Description  | Notes
------------- | ------------- | ------------- | -------------
 **authenticator_group_request** | [**AuthenticatorGroupRequest**](AuthenticatorGroupRequest.md)|  | 

### Return type

[**AuthenticatorGroup**](AuthenticatorGroup.md)

### Authorization

[apiToken](../README.md#apiToken), [oauth2](../README.md#oauth2)

### HTTP request headers

 - **Content-Type**: application/json
 - **Accept**: application/json

### HTTP response details

| Status code | Description | Response headers |
|-------------|-------------|------------------|
**201** | Created |  -  |
**400** | Bad Request |  -  |
**403** | Forbidden |  -  |
**429** | Too Many Requests |  -  |

[[Back to top]](#) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to Model list]](../README.md#documentation-for-models) [[Back to README]](../README.md)

# **delete_authenticator_group**
> delete_authenticator_group(group_id)

Delete an authenticator group

Deletes an authenticator group. Ensure that you remove authenticator groups from authenticator enrollment policies before you delete the authenticator group.   An HTTP 400 error is returned if you try to delete a group that's currently referenced by an authenticator enrollment policy. 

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
    api_instance = okta.AuthenticatorGroupApi(api_client)
    group_id = 'arg7xus97faIAgmti0' # str | The `id` of the authenticator group

    try:
        # Delete an authenticator group
        api_instance.delete_authenticator_group(group_id)
    except Exception as e:
        print("Exception when calling AuthenticatorGroupApi->delete_authenticator_group: %s\n" % e)
```



### Parameters


Name | Type | Description  | Notes
------------- | ------------- | ------------- | -------------
 **group_id** | **str**| The &#x60;id&#x60; of the authenticator group | 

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
**400** | Bad Request |  -  |
**403** | Forbidden |  -  |
**404** | Not Found |  -  |
**429** | Too Many Requests |  -  |

[[Back to top]](#) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to Model list]](../README.md#documentation-for-models) [[Back to README]](../README.md)

# **get_authenticator_group**
> AuthenticatorGroup get_authenticator_group(group_id)

Retrieve an authenticator group

Retrieves an authenticator group by ID

### Example

* Api Key Authentication (apiToken):
* OAuth Authentication (oauth2):

```python
import okta
from okta.models.authenticator_group import AuthenticatorGroup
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
    api_instance = okta.AuthenticatorGroupApi(api_client)
    group_id = 'arg7xus97faIAgmti0' # str | The `id` of the authenticator group

    try:
        # Retrieve an authenticator group
        api_response = api_instance.get_authenticator_group(group_id)
        print("The response of AuthenticatorGroupApi->get_authenticator_group:\n")
        pprint(api_response)
    except Exception as e:
        print("Exception when calling AuthenticatorGroupApi->get_authenticator_group: %s\n" % e)
```



### Parameters


Name | Type | Description  | Notes
------------- | ------------- | ------------- | -------------
 **group_id** | **str**| The &#x60;id&#x60; of the authenticator group | 

### Return type

[**AuthenticatorGroup**](AuthenticatorGroup.md)

### Authorization

[apiToken](../README.md#apiToken), [oauth2](../README.md#oauth2)

### HTTP request headers

 - **Content-Type**: Not defined
 - **Accept**: application/json

### HTTP response details

| Status code | Description | Response headers |
|-------------|-------------|------------------|
**200** | Success |  -  |
**403** | Forbidden |  -  |
**404** | Not Found |  -  |
**429** | Too Many Requests |  -  |

[[Back to top]](#) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to Model list]](../README.md#documentation-for-models) [[Back to README]](../README.md)

# **list_authenticator_groups**
> List[AuthenticatorGroup] list_authenticator_groups()

List all authenticator groups

Lists all authenticator groups in your org

### Example

* Api Key Authentication (apiToken):
* OAuth Authentication (oauth2):

```python
import okta
from okta.models.authenticator_group import AuthenticatorGroup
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
    api_instance = okta.AuthenticatorGroupApi(api_client)

    try:
        # List all authenticator groups
        api_response = api_instance.list_authenticator_groups()
        print("The response of AuthenticatorGroupApi->list_authenticator_groups:\n")
        pprint(api_response)
    except Exception as e:
        print("Exception when calling AuthenticatorGroupApi->list_authenticator_groups: %s\n" % e)
```



### Parameters

This endpoint does not need any parameter.

### Return type

[**List[AuthenticatorGroup]**](AuthenticatorGroup.md)

### Authorization

[apiToken](../README.md#apiToken), [oauth2](../README.md#oauth2)

### HTTP request headers

 - **Content-Type**: Not defined
 - **Accept**: application/json

### HTTP response details

| Status code | Description | Response headers |
|-------------|-------------|------------------|
**200** | Success |  -  |
**403** | Forbidden |  -  |
**429** | Too Many Requests |  -  |

[[Back to top]](#) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to Model list]](../README.md#documentation-for-models) [[Back to README]](../README.md)

# **replace_authenticator_group**
> AuthenticatorGroup replace_authenticator_group(group_id, authenticator_group_request)

Replace an authenticator group

Replaces an authenticator group.   When you update the authenticators in a group, that change is immediately applied in all authenticator enrollment policies that reference the authenticator group.

### Example

* Api Key Authentication (apiToken):
* OAuth Authentication (oauth2):

```python
import okta
from okta.models.authenticator_group import AuthenticatorGroup
from okta.models.authenticator_group_request import AuthenticatorGroupRequest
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
    api_instance = okta.AuthenticatorGroupApi(api_client)
    group_id = 'arg7xus97faIAgmti0' # str | The `id` of the authenticator group
    authenticator_group_request = okta.AuthenticatorGroupRequest() # AuthenticatorGroupRequest | 

    try:
        # Replace an authenticator group
        api_response = api_instance.replace_authenticator_group(group_id, authenticator_group_request)
        print("The response of AuthenticatorGroupApi->replace_authenticator_group:\n")
        pprint(api_response)
    except Exception as e:
        print("Exception when calling AuthenticatorGroupApi->replace_authenticator_group: %s\n" % e)
```



### Parameters


Name | Type | Description  | Notes
------------- | ------------- | ------------- | -------------
 **group_id** | **str**| The &#x60;id&#x60; of the authenticator group | 
 **authenticator_group_request** | [**AuthenticatorGroupRequest**](AuthenticatorGroupRequest.md)|  | 

### Return type

[**AuthenticatorGroup**](AuthenticatorGroup.md)

### Authorization

[apiToken](../README.md#apiToken), [oauth2](../README.md#oauth2)

### HTTP request headers

 - **Content-Type**: application/json
 - **Accept**: application/json

### HTTP response details

| Status code | Description | Response headers |
|-------------|-------------|------------------|
**200** | Success |  -  |
**400** | Bad Request |  -  |
**403** | Forbidden |  -  |
**404** | Not Found |  -  |
**429** | Too Many Requests |  -  |

[[Back to top]](#) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to Model list]](../README.md#documentation-for-models) [[Back to README]](../README.md)

