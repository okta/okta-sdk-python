# okta.EmailServerApi

All URIs are relative to *https://subdomain.okta.com*

Method | HTTP request | Description
------------- | ------------- | -------------
[**create_email_server**](EmailServerApi.md#create_email_server) | **POST** /api/v1/email-servers | Create a custom SMTP server
[**delete_email_server**](EmailServerApi.md#delete_email_server) | **DELETE** /api/v1/email-servers/{emailServerId} | Delete an SMTP server configuration
[**get_email_server**](EmailServerApi.md#get_email_server) | **GET** /api/v1/email-servers/{emailServerId} | Retrieve an SMTP server configuration
[**list_email_servers**](EmailServerApi.md#list_email_servers) | **GET** /api/v1/email-servers | List all enrolled SMTP servers
[**test_email_server**](EmailServerApi.md#test_email_server) | **POST** /api/v1/email-servers/{emailServerId}/test | Test an SMTP server configuration
[**update_email_server**](EmailServerApi.md#update_email_server) | **PATCH** /api/v1/email-servers/{emailServerId} | Update an SMTP server configuration


# **create_email_server**
> BaseEmailServer create_email_server(base_email_server_create=base_email_server_create)

Create a custom SMTP server

Creates a custom email SMTP server configuration for your org.  For more information about configuring the OAuth 2.0 authentication methods, see [Custom email providers with OAuth 2.0](https://developer.okta.com/docs/guides/custom-smtp/main/).

### Example

* Api Key Authentication (apiToken):
* OAuth Authentication (oauth2):

```python
import okta
from okta.models.base_email_server import BaseEmailServer
from okta.models.base_email_server_create import BaseEmailServerCreate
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
    api_instance = okta.EmailServerApi(api_client)
    base_email_server_create = okta.BaseEmailServerCreate() # BaseEmailServerCreate |  (optional)

    try:
        # Create a custom SMTP server
        api_response = api_instance.create_email_server(base_email_server_create=base_email_server_create)
        print("The response of EmailServerApi->create_email_server:\n")
        pprint(api_response)
    except Exception as e:
        print("Exception when calling EmailServerApi->create_email_server: %s\n" % e)
```



### Parameters


Name | Type | Description  | Notes
------------- | ------------- | ------------- | -------------
 **base_email_server_create** | [**BaseEmailServerCreate**](BaseEmailServerCreate.md)|  | [optional] 

### Return type

[**BaseEmailServer**](BaseEmailServer.md)

### Authorization

[apiToken](../README.md#apiToken), [oauth2](../README.md#oauth2)

### HTTP request headers

 - **Content-Type**: application/json
 - **Accept**: application/json

### HTTP response details

| Status code | Description | Response headers |
|-------------|-------------|------------------|
**201** | Successfully enrolled server credentials |  -  |
**400** | Bad Request |  -  |
**403** | Forbidden |  -  |
**429** | Too Many Requests |  -  |

[[Back to top]](#) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to Model list]](../README.md#documentation-for-models) [[Back to README]](../README.md)

# **delete_email_server**
> delete_email_server(email_server_id)

Delete an SMTP server configuration

Deletes the specified custom SMTP server configuration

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
    api_instance = okta.EmailServerApi(api_client)
    email_server_id = 'email_server_id_example' # str | 

    try:
        # Delete an SMTP server configuration
        api_instance.delete_email_server(email_server_id)
    except Exception as e:
        print("Exception when calling EmailServerApi->delete_email_server: %s\n" % e)
```



### Parameters


Name | Type | Description  | Notes
------------- | ------------- | ------------- | -------------
 **email_server_id** | **str**|  | 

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
**204** | No content |  -  |
**403** | Forbidden |  -  |
**404** | Not Found |  -  |
**429** | Too Many Requests |  -  |

[[Back to top]](#) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to Model list]](../README.md#documentation-for-models) [[Back to README]](../README.md)

# **get_email_server**
> BaseEmailServer get_email_server(email_server_id)

Retrieve an SMTP server configuration

Retrieves the specified custom SMTP server configuration

### Example

* Api Key Authentication (apiToken):
* OAuth Authentication (oauth2):

```python
import okta
from okta.models.base_email_server import BaseEmailServer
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
    api_instance = okta.EmailServerApi(api_client)
    email_server_id = 'email_server_id_example' # str | 

    try:
        # Retrieve an SMTP server configuration
        api_response = api_instance.get_email_server(email_server_id)
        print("The response of EmailServerApi->get_email_server:\n")
        pprint(api_response)
    except Exception as e:
        print("Exception when calling EmailServerApi->get_email_server: %s\n" % e)
```



### Parameters


Name | Type | Description  | Notes
------------- | ------------- | ------------- | -------------
 **email_server_id** | **str**|  | 

### Return type

[**BaseEmailServer**](BaseEmailServer.md)

### Authorization

[apiToken](../README.md#apiToken), [oauth2](../README.md#oauth2)

### HTTP request headers

 - **Content-Type**: Not defined
 - **Accept**: application/json

### HTTP response details

| Status code | Description | Response headers |
|-------------|-------------|------------------|
**200** | OK |  -  |
**403** | Forbidden |  -  |
**404** | Not Found |  -  |
**429** | Too Many Requests |  -  |

[[Back to top]](#) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to Model list]](../README.md#documentation-for-models) [[Back to README]](../README.md)

# **list_email_servers**
> EmailServerListResponse list_email_servers()

List all enrolled SMTP servers

Lists all the enrolled custom SMTP server configurations

### Example

* Api Key Authentication (apiToken):
* OAuth Authentication (oauth2):

```python
import okta
from okta.models.email_server_list_response import EmailServerListResponse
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
    api_instance = okta.EmailServerApi(api_client)

    try:
        # List all enrolled SMTP servers
        api_response = api_instance.list_email_servers()
        print("The response of EmailServerApi->list_email_servers:\n")
        pprint(api_response)
    except Exception as e:
        print("Exception when calling EmailServerApi->list_email_servers: %s\n" % e)
```



### Parameters

This endpoint does not need any parameter.

### Return type

[**EmailServerListResponse**](EmailServerListResponse.md)

### Authorization

[apiToken](../README.md#apiToken), [oauth2](../README.md#oauth2)

### HTTP request headers

 - **Content-Type**: Not defined
 - **Accept**: application/json

### HTTP response details

| Status code | Description | Response headers |
|-------------|-------------|------------------|
**200** | OK |  -  |
**403** | Forbidden |  -  |
**429** | Too Many Requests |  -  |

[[Back to top]](#) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to Model list]](../README.md#documentation-for-models) [[Back to README]](../README.md)

# **test_email_server**
> test_email_server(email_server_id, email_test_addresses=email_test_addresses)

Test an SMTP server configuration

Tests the specified custom SMTP server configuration

### Example

* Api Key Authentication (apiToken):
* OAuth Authentication (oauth2):

```python
import okta
from okta.models.email_test_addresses import EmailTestAddresses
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
    api_instance = okta.EmailServerApi(api_client)
    email_server_id = 'email_server_id_example' # str | 
    email_test_addresses = okta.EmailTestAddresses() # EmailTestAddresses |  (optional)

    try:
        # Test an SMTP server configuration
        api_instance.test_email_server(email_server_id, email_test_addresses=email_test_addresses)
    except Exception as e:
        print("Exception when calling EmailServerApi->test_email_server: %s\n" % e)
```



### Parameters


Name | Type | Description  | Notes
------------- | ------------- | ------------- | -------------
 **email_server_id** | **str**|  | 
 **email_test_addresses** | [**EmailTestAddresses**](EmailTestAddresses.md)|  | [optional] 

### Return type

void (empty response body)

### Authorization

[apiToken](../README.md#apiToken), [oauth2](../README.md#oauth2)

### HTTP request headers

 - **Content-Type**: application/json
 - **Accept**: application/json

### HTTP response details

| Status code | Description | Response headers |
|-------------|-------------|------------------|
**204** | No content |  -  |
**400** | Bad Request |  -  |
**403** | Forbidden |  -  |
**404** | Not Found |  -  |
**429** | Too Many Requests |  -  |

[[Back to top]](#) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to Model list]](../README.md#documentation-for-models) [[Back to README]](../README.md)

# **update_email_server**
> BaseEmailServer update_email_server(email_server_id, base_email_server=base_email_server)

Update an SMTP server configuration

Updates the specified custom SMTP server configuration  > **Note:** When you update an SMTP server configuration that uses OAuth 2.0 authentication, the [`authType`](#components/schemas/BaseEmailServer/properties/authType) property is required in the request body.

### Example

* Api Key Authentication (apiToken):
* OAuth Authentication (oauth2):

```python
import okta
from okta.models.base_email_server import BaseEmailServer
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
    api_instance = okta.EmailServerApi(api_client)
    email_server_id = 'email_server_id_example' # str | 
    base_email_server = okta.BaseEmailServer() # BaseEmailServer |  (optional)

    try:
        # Update an SMTP server configuration
        api_response = api_instance.update_email_server(email_server_id, base_email_server=base_email_server)
        print("The response of EmailServerApi->update_email_server:\n")
        pprint(api_response)
    except Exception as e:
        print("Exception when calling EmailServerApi->update_email_server: %s\n" % e)
```



### Parameters


Name | Type | Description  | Notes
------------- | ------------- | ------------- | -------------
 **email_server_id** | **str**|  | 
 **base_email_server** | [**BaseEmailServer**](BaseEmailServer.md)|  | [optional] 

### Return type

[**BaseEmailServer**](BaseEmailServer.md)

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
**403** | Forbidden |  -  |
**404** | Not Found |  -  |
**429** | Too Many Requests |  -  |

[[Back to top]](#) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to Model list]](../README.md#documentation-for-models) [[Back to README]](../README.md)

