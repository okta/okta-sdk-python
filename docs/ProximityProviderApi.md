# okta.ProximityProviderApi

All URIs are relative to *https://subdomain.okta.com*

Method | HTTP request | Description
------------- | ------------- | -------------
[**get_by_proximity_provider_type**](ProximityProviderApi.md#get_by_proximity_provider_type) | **GET** /api/v1/proximity-providers/{proximityProviderType} | Retrieve the supported items for a proximity provider type
[**list_proximity_provider_types**](ProximityProviderApi.md#list_proximity_provider_types) | **GET** /api/v1/proximity-providers | List all proximity provider types


# **get_by_proximity_provider_type**
> ProximityProvider get_by_proximity_provider_type(proximity_provider_type)

Retrieve the supported items for a proximity provider type

Retrieves the Okta-defined catalog of supported items for a proximity provider type

### Example

* Api Key Authentication (apiToken):
* OAuth Authentication (oauth2):

```python
import okta
from okta.models.proximity_provider import ProximityProvider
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
    api_instance = okta.ProximityProviderApi(api_client)
    proximity_provider_type = 'nfc_pin' # str | The type of proximity provider

    try:
        # Retrieve the supported items for a proximity provider type
        api_response = api_instance.get_by_proximity_provider_type(proximity_provider_type)
        print("The response of ProximityProviderApi->get_by_proximity_provider_type:\n")
        pprint(api_response)
    except Exception as e:
        print("Exception when calling ProximityProviderApi->get_by_proximity_provider_type: %s\n" % e)
```



### Parameters


Name | Type | Description  | Notes
------------- | ------------- | ------------- | -------------
 **proximity_provider_type** | **str**| The type of proximity provider | 

### Return type

[**ProximityProvider**](ProximityProvider.md)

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

# **list_proximity_provider_types**
> List[ProximityProviderListInner] list_proximity_provider_types()

List all proximity provider types

Lists all proximity provider types that your org supports. NFC is the only supported type, currently.

### Example

* Api Key Authentication (apiToken):
* OAuth Authentication (oauth2):

```python
import okta
from okta.models.proximity_provider_list_inner import ProximityProviderListInner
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
    api_instance = okta.ProximityProviderApi(api_client)

    try:
        # List all proximity provider types
        api_response = api_instance.list_proximity_provider_types()
        print("The response of ProximityProviderApi->list_proximity_provider_types:\n")
        pprint(api_response)
    except Exception as e:
        print("Exception when calling ProximityProviderApi->list_proximity_provider_types: %s\n" % e)
```



### Parameters

This endpoint does not need any parameter.

### Return type

[**List[ProximityProviderListInner]**](ProximityProviderListInner.md)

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

