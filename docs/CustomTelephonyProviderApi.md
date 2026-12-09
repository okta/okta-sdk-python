# okta.CustomTelephonyProviderApi

All URIs are relative to *https://subdomain.okta.com*

Method | HTTP request | Description
------------- | ------------- | -------------
[**activate_custom_telephony_credential**](CustomTelephonyProviderApi.md#activate_custom_telephony_credential) | **POST** /api/v1/telephony-providers/{customTelephonyProviderId}/lifecycle/activate | Activate a custom telephony provider
[**create_custom_telephony_provider_credentials**](CustomTelephonyProviderApi.md#create_custom_telephony_provider_credentials) | **POST** /api/v1/telephony-providers | Create a custom telephony provider
[**deactivate_custom_telephony_credential**](CustomTelephonyProviderApi.md#deactivate_custom_telephony_credential) | **POST** /api/v1/telephony-providers/{customTelephonyProviderId}/lifecycle/deactivate | Deactivate a custom telephony provider
[**delete_custom_telephony_provider_credential**](CustomTelephonyProviderApi.md#delete_custom_telephony_provider_credential) | **DELETE** /api/v1/telephony-providers/{customTelephonyProviderId} | Delete a custom telephony provider
[**get_custom_telephony_provider_credential**](CustomTelephonyProviderApi.md#get_custom_telephony_provider_credential) | **GET** /api/v1/telephony-providers/{customTelephonyProviderId} | Retrieve a custom telephony provider
[**list_all_custom_telephony_provider_credentials**](CustomTelephonyProviderApi.md#list_all_custom_telephony_provider_credentials) | **GET** /api/v1/telephony-providers | List all custom telephony providers
[**send_test_custom_telephony_provider_credential**](CustomTelephonyProviderApi.md#send_test_custom_telephony_provider_credential) | **POST** /api/v1/telephony-providers/{customTelephonyProviderId}/test | Send a test message from a custom telephony provider
[**set_as_primary_custom_telephony_credential**](CustomTelephonyProviderApi.md#set_as_primary_custom_telephony_credential) | **POST** /api/v1/telephony-providers/{customTelephonyProviderId}/setAsPrimary | Set a custom telephony provider as a primary telephony provider
[**update_custom_telephony_provider_credential**](CustomTelephonyProviderApi.md#update_custom_telephony_provider_credential) | **PATCH** /api/v1/telephony-providers/{customTelephonyProviderId} | Update a custom telephony provider credential


# **activate_custom_telephony_credential**
> CustomTelephonyProviderCredentialResponse activate_custom_telephony_credential(custom_telephony_provider_id)

Activate a custom telephony provider

Activates a custom telephony provider by its ID. You must activate a provider before it can be used.

### Example

* Api Key Authentication (apiToken):
* OAuth Authentication (oauth2):

```python
import okta
from okta.models.custom_telephony_provider_credential_response import CustomTelephonyProviderCredentialResponse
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
    api_instance = okta.CustomTelephonyProviderApi(api_client)
    custom_telephony_provider_id = 'custom_telephony_provider_id_example' # str | The ID of the custom telephony provider

    try:
        # Activate a custom telephony provider
        api_response = api_instance.activate_custom_telephony_credential(custom_telephony_provider_id)
        print("The response of CustomTelephonyProviderApi->activate_custom_telephony_credential:\n")
        pprint(api_response)
    except Exception as e:
        print("Exception when calling CustomTelephonyProviderApi->activate_custom_telephony_credential: %s\n" % e)
```



### Parameters


Name | Type | Description  | Notes
------------- | ------------- | ------------- | -------------
 **custom_telephony_provider_id** | **str**| The ID of the custom telephony provider | 

### Return type

[**CustomTelephonyProviderCredentialResponse**](CustomTelephonyProviderCredentialResponse.md)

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

[[Back to top]](#) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to Model list]](../README.md#documentation-for-models) [[Back to README]](../README.md)

# **create_custom_telephony_provider_credentials**
> CustomTelephonyProviderCredentialResponse create_custom_telephony_provider_credentials(custom_telephony_provider_credential_create_request)

Create a custom telephony provider

Creates a custom telephony provider with the provided credentials

### Example

* Api Key Authentication (apiToken):
* OAuth Authentication (oauth2):

```python
import okta
from okta.models.custom_telephony_provider_credential_create_request import CustomTelephonyProviderCredentialCreateRequest
from okta.models.custom_telephony_provider_credential_response import CustomTelephonyProviderCredentialResponse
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
    api_instance = okta.CustomTelephonyProviderApi(api_client)
    custom_telephony_provider_credential_create_request = okta.CustomTelephonyProviderCredentialCreateRequest() # CustomTelephonyProviderCredentialCreateRequest | 

    try:
        # Create a custom telephony provider
        api_response = api_instance.create_custom_telephony_provider_credentials(custom_telephony_provider_credential_create_request)
        print("The response of CustomTelephonyProviderApi->create_custom_telephony_provider_credentials:\n")
        pprint(api_response)
    except Exception as e:
        print("Exception when calling CustomTelephonyProviderApi->create_custom_telephony_provider_credentials: %s\n" % e)
```



### Parameters


Name | Type | Description  | Notes
------------- | ------------- | ------------- | -------------
 **custom_telephony_provider_credential_create_request** | [**CustomTelephonyProviderCredentialCreateRequest**](CustomTelephonyProviderCredentialCreateRequest.md)|  | 

### Return type

[**CustomTelephonyProviderCredentialResponse**](CustomTelephonyProviderCredentialResponse.md)

### Authorization

[apiToken](../README.md#apiToken), [oauth2](../README.md#oauth2)

### HTTP request headers

 - **Content-Type**: application/json
 - **Accept**: application/json

### HTTP response details

| Status code | Description | Response headers |
|-------------|-------------|------------------|
**201** | Created |  -  |
**403** | Forbidden |  -  |

[[Back to top]](#) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to Model list]](../README.md#documentation-for-models) [[Back to README]](../README.md)

# **deactivate_custom_telephony_credential**
> CustomTelephonyProviderCredentialResponse deactivate_custom_telephony_credential(custom_telephony_provider_id)

Deactivate a custom telephony provider

Deactivates a custom telephony provider by its ID. Keep the following points in mind when you deactivate a provider: * You must deactivate a provider before deleting it. * If you have two telephony providers configured, and both are active, you can only deactivate the secondary provider. The second provider is the one that isn't set as the primary provider.

### Example

* Api Key Authentication (apiToken):
* OAuth Authentication (oauth2):

```python
import okta
from okta.models.custom_telephony_provider_credential_response import CustomTelephonyProviderCredentialResponse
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
    api_instance = okta.CustomTelephonyProviderApi(api_client)
    custom_telephony_provider_id = 'custom_telephony_provider_id_example' # str | The ID of the custom telephony provider

    try:
        # Deactivate a custom telephony provider
        api_response = api_instance.deactivate_custom_telephony_credential(custom_telephony_provider_id)
        print("The response of CustomTelephonyProviderApi->deactivate_custom_telephony_credential:\n")
        pprint(api_response)
    except Exception as e:
        print("Exception when calling CustomTelephonyProviderApi->deactivate_custom_telephony_credential: %s\n" % e)
```



### Parameters


Name | Type | Description  | Notes
------------- | ------------- | ------------- | -------------
 **custom_telephony_provider_id** | **str**| The ID of the custom telephony provider | 

### Return type

[**CustomTelephonyProviderCredentialResponse**](CustomTelephonyProviderCredentialResponse.md)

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

[[Back to top]](#) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to Model list]](../README.md#documentation-for-models) [[Back to README]](../README.md)

# **delete_custom_telephony_provider_credential**
> delete_custom_telephony_provider_credential(custom_telephony_provider_id)

Delete a custom telephony provider

Deletes a custom telephony provider by its ID.  Before you delete a provider, ensure that it is [deactivated](/openapi/okta-management/management/tags/customtelephonyprovider/other/deactivatecustomtelephonycredential). Consider setting up another telephony provider if you still plan to use telephony in your org. See [Set up an external telephony provider](https://help.okta.com/okta_help.htm?type=oie&id=about-telephony).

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
    api_instance = okta.CustomTelephonyProviderApi(api_client)
    custom_telephony_provider_id = 'custom_telephony_provider_id_example' # str | The ID of the custom telephony provider

    try:
        # Delete a custom telephony provider
        api_instance.delete_custom_telephony_provider_credential(custom_telephony_provider_id)
    except Exception as e:
        print("Exception when calling CustomTelephonyProviderApi->delete_custom_telephony_provider_credential: %s\n" % e)
```



### Parameters


Name | Type | Description  | Notes
------------- | ------------- | ------------- | -------------
 **custom_telephony_provider_id** | **str**| The ID of the custom telephony provider | 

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
**403** | Forbidden |  -  |
**404** | Not Found |  -  |

[[Back to top]](#) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to Model list]](../README.md#documentation-for-models) [[Back to README]](../README.md)

# **get_custom_telephony_provider_credential**
> CustomTelephonyProviderCredentialResponse get_custom_telephony_provider_credential(custom_telephony_provider_id)

Retrieve a custom telephony provider

Retrieves the details of a custom telephony provider by its ID

### Example

* Api Key Authentication (apiToken):
* OAuth Authentication (oauth2):

```python
import okta
from okta.models.custom_telephony_provider_credential_response import CustomTelephonyProviderCredentialResponse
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
    api_instance = okta.CustomTelephonyProviderApi(api_client)
    custom_telephony_provider_id = 'custom_telephony_provider_id_example' # str | The ID of the custom telephony provider

    try:
        # Retrieve a custom telephony provider
        api_response = api_instance.get_custom_telephony_provider_credential(custom_telephony_provider_id)
        print("The response of CustomTelephonyProviderApi->get_custom_telephony_provider_credential:\n")
        pprint(api_response)
    except Exception as e:
        print("Exception when calling CustomTelephonyProviderApi->get_custom_telephony_provider_credential: %s\n" % e)
```



### Parameters


Name | Type | Description  | Notes
------------- | ------------- | ------------- | -------------
 **custom_telephony_provider_id** | **str**| The ID of the custom telephony provider | 

### Return type

[**CustomTelephonyProviderCredentialResponse**](CustomTelephonyProviderCredentialResponse.md)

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

[[Back to top]](#) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to Model list]](../README.md#documentation-for-models) [[Back to README]](../README.md)

# **list_all_custom_telephony_provider_credentials**
> List[CustomTelephonyProviderCredentialResponse] list_all_custom_telephony_provider_credentials()

List all custom telephony providers

Lists all custom telephony providers that are configured in your org

### Example

* Api Key Authentication (apiToken):
* OAuth Authentication (oauth2):

```python
import okta
from okta.models.custom_telephony_provider_credential_response import CustomTelephonyProviderCredentialResponse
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
    api_instance = okta.CustomTelephonyProviderApi(api_client)

    try:
        # List all custom telephony providers
        api_response = api_instance.list_all_custom_telephony_provider_credentials()
        print("The response of CustomTelephonyProviderApi->list_all_custom_telephony_provider_credentials:\n")
        pprint(api_response)
    except Exception as e:
        print("Exception when calling CustomTelephonyProviderApi->list_all_custom_telephony_provider_credentials: %s\n" % e)
```



### Parameters

This endpoint does not need any parameter.

### Return type

[**List[CustomTelephonyProviderCredentialResponse]**](CustomTelephonyProviderCredentialResponse.md)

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

[[Back to top]](#) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to Model list]](../README.md#documentation-for-models) [[Back to README]](../README.md)

# **send_test_custom_telephony_provider_credential**
> send_test_custom_telephony_provider_credential(custom_telephony_provider_id, custom_telephony_provider_credential_send_test_request)

Send a test message from a custom telephony provider

Sends a test message (SMS or call) using the specified custom telephony provider to verify that the provider is configured correctly.  You must provide a valid phone number and country code to send the test message. Send it to a phone number that you have access to so you can confirm that the message was received.

### Example

* Api Key Authentication (apiToken):
* OAuth Authentication (oauth2):

```python
import okta
from okta.models.custom_telephony_provider_credential_send_test_request import CustomTelephonyProviderCredentialSendTestRequest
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
    api_instance = okta.CustomTelephonyProviderApi(api_client)
    custom_telephony_provider_id = 'custom_telephony_provider_id_example' # str | The ID of the custom telephony provider
    custom_telephony_provider_credential_send_test_request = okta.CustomTelephonyProviderCredentialSendTestRequest() # CustomTelephonyProviderCredentialSendTestRequest | 

    try:
        # Send a test message from a custom telephony provider
        api_instance.send_test_custom_telephony_provider_credential(custom_telephony_provider_id, custom_telephony_provider_credential_send_test_request)
    except Exception as e:
        print("Exception when calling CustomTelephonyProviderApi->send_test_custom_telephony_provider_credential: %s\n" % e)
```



### Parameters


Name | Type | Description  | Notes
------------- | ------------- | ------------- | -------------
 **custom_telephony_provider_id** | **str**| The ID of the custom telephony provider | 
 **custom_telephony_provider_credential_send_test_request** | [**CustomTelephonyProviderCredentialSendTestRequest**](CustomTelephonyProviderCredentialSendTestRequest.md)|  | 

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
**204** | No Content |  -  |
**400** | Bad Request |  -  |
**403** | Forbidden |  -  |

[[Back to top]](#) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to Model list]](../README.md#documentation-for-models) [[Back to README]](../README.md)

# **set_as_primary_custom_telephony_credential**
> CustomTelephonyProviderCredentialResponse set_as_primary_custom_telephony_credential(custom_telephony_provider_id)

Set a custom telephony provider as a primary telephony provider

Sets a custom telephony provider as the primary telephony provider for the org. You can only set one provider as a primary provider at a time.

### Example

* Api Key Authentication (apiToken):
* OAuth Authentication (oauth2):

```python
import okta
from okta.models.custom_telephony_provider_credential_response import CustomTelephonyProviderCredentialResponse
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
    api_instance = okta.CustomTelephonyProviderApi(api_client)
    custom_telephony_provider_id = 'custom_telephony_provider_id_example' # str | The ID of the custom telephony provider

    try:
        # Set a custom telephony provider as a primary telephony provider
        api_response = api_instance.set_as_primary_custom_telephony_credential(custom_telephony_provider_id)
        print("The response of CustomTelephonyProviderApi->set_as_primary_custom_telephony_credential:\n")
        pprint(api_response)
    except Exception as e:
        print("Exception when calling CustomTelephonyProviderApi->set_as_primary_custom_telephony_credential: %s\n" % e)
```



### Parameters


Name | Type | Description  | Notes
------------- | ------------- | ------------- | -------------
 **custom_telephony_provider_id** | **str**| The ID of the custom telephony provider | 

### Return type

[**CustomTelephonyProviderCredentialResponse**](CustomTelephonyProviderCredentialResponse.md)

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

[[Back to top]](#) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to Model list]](../README.md#documentation-for-models) [[Back to README]](../README.md)

# **update_custom_telephony_provider_credential**
> CustomTelephonyProviderCredentialResponse update_custom_telephony_provider_credential(custom_telephony_provider_id, custom_telephony_provider_credential_update_request)

Update a custom telephony provider credential

Updates the credentials of an existing custom telephony provider

### Example

* Api Key Authentication (apiToken):
* OAuth Authentication (oauth2):

```python
import okta
from okta.models.custom_telephony_provider_credential_response import CustomTelephonyProviderCredentialResponse
from okta.models.custom_telephony_provider_credential_update_request import CustomTelephonyProviderCredentialUpdateRequest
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
    api_instance = okta.CustomTelephonyProviderApi(api_client)
    custom_telephony_provider_id = 'custom_telephony_provider_id_example' # str | The ID of the custom telephony provider
    custom_telephony_provider_credential_update_request = okta.CustomTelephonyProviderCredentialUpdateRequest() # CustomTelephonyProviderCredentialUpdateRequest | 

    try:
        # Update a custom telephony provider credential
        api_response = api_instance.update_custom_telephony_provider_credential(custom_telephony_provider_id, custom_telephony_provider_credential_update_request)
        print("The response of CustomTelephonyProviderApi->update_custom_telephony_provider_credential:\n")
        pprint(api_response)
    except Exception as e:
        print("Exception when calling CustomTelephonyProviderApi->update_custom_telephony_provider_credential: %s\n" % e)
```



### Parameters


Name | Type | Description  | Notes
------------- | ------------- | ------------- | -------------
 **custom_telephony_provider_id** | **str**| The ID of the custom telephony provider | 
 **custom_telephony_provider_credential_update_request** | [**CustomTelephonyProviderCredentialUpdateRequest**](CustomTelephonyProviderCredentialUpdateRequest.md)|  | 

### Return type

[**CustomTelephonyProviderCredentialResponse**](CustomTelephonyProviderCredentialResponse.md)

### Authorization

[apiToken](../README.md#apiToken), [oauth2](../README.md#oauth2)

### HTTP request headers

 - **Content-Type**: application/json
 - **Accept**: application/json

### HTTP response details

| Status code | Description | Response headers |
|-------------|-------------|------------------|
**200** | OK |  -  |
**403** | Forbidden |  -  |
**404** | Not Found |  -  |

[[Back to top]](#) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to Model list]](../README.md#documentation-for-models) [[Back to README]](../README.md)

