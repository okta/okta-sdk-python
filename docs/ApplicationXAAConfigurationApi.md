# okta.ApplicationXAAConfigurationApi

All URIs are relative to *https://subdomain.okta.com*

Method | HTTP request | Description
------------- | ------------- | -------------
[**get_xaa_resource_server**](ApplicationXAAConfigurationApi.md#get_xaa_resource_server) | **GET** /api/v1/apps/{appId}/xaa/resource-server | Retrieve the XAA resource server metadata


# **get_xaa_resource_server**
> XAAResourceServer get_xaa_resource_server(app_id)

Retrieve the XAA resource server metadata

Retrieves the XAA resource server metadata for the specified app. The response includes the issuer that identifies the app's authorization server, the resources it protects, and the scopes it accepts.  An app returns the XAA resource server metadata only if it's created from an XAA-enabled resource integration in the Okta Integration Network (OIN) catalog. If you request the XAA metadata on an app that's not created from an XAA resource integration from the OIN, then a `404 Not Found` error is returned.  > **Note:** The `issuer` property on the OIN resource app integration can be an expression that supports [Okta Expression Language's app properties](https://developer.okta.com/docs/reference/okta-expression-language/#application-properties). The XAA resource app instance returns the fully resolved `issuer` expression for its XAA metadata. > If the `issuer` expression can't be resolved, then a `400 Bad Request` error is returned. 

### Example

* Api Key Authentication (apiToken):
* OAuth Authentication (oauth2):

```python
import okta
from okta.models.xaa_resource_server import XAAResourceServer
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
    api_instance = okta.ApplicationXAAConfigurationApi(api_client)
    app_id = '0oafxqCAJWWGELFTYASJ' # str | Application ID

    try:
        # Retrieve the XAA resource server metadata
        api_response = api_instance.get_xaa_resource_server(app_id)
        print("The response of ApplicationXAAConfigurationApi->get_xaa_resource_server:\n")
        pprint(api_response)
    except Exception as e:
        print("Exception when calling ApplicationXAAConfigurationApi->get_xaa_resource_server: %s\n" % e)
```



### Parameters


Name | Type | Description  | Notes
------------- | ------------- | ------------- | -------------
 **app_id** | **str**| Application ID | 

### Return type

[**XAAResourceServer**](XAAResourceServer.md)

### Authorization

[apiToken](../README.md#apiToken), [oauth2](../README.md#oauth2)

### HTTP request headers

 - **Content-Type**: Not defined
 - **Accept**: application/json

### HTTP response details

| Status code | Description | Response headers |
|-------------|-------------|------------------|
**200** | Success |  -  |
**400** | Bad Request |  -  |
**401** | Unauthorized |  -  |
**403** | Forbidden |  -  |
**404** | Not Found |  -  |
**429** | Too Many Requests |  -  |

[[Back to top]](#) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to Model list]](../README.md#documentation-for-models) [[Back to README]](../README.md)

