# okta.ApplicationInterclientTrustMappingsApi

All URIs are relative to *https://subdomain.okta.com*

Method | HTTP request | Description
------------- | ------------- | -------------
[**create_interclient_trust_mapping**](ApplicationInterclientTrustMappingsApi.md#create_interclient_trust_mapping) | **POST** /api/v1/apps/{appId}/interclient-allowed-apps | Create an allowed app mapping for a target app
[**delete_interclient_trust_mapping**](ApplicationInterclientTrustMappingsApi.md#delete_interclient_trust_mapping) | **DELETE** /api/v1/apps/{appId}/interclient-allowed-apps/{allowedAppId} | Delete an interclient trust mapping
[**list_interclient_allowed_applications**](ApplicationInterclientTrustMappingsApi.md#list_interclient_allowed_applications) | **GET** /api/v1/apps/{appId}/interclient-allowed-apps | List all allowed apps for a target app
[**list_interclient_target_applications**](ApplicationInterclientTrustMappingsApi.md#list_interclient_target_applications) | **GET** /api/v1/apps/{appId}/interclient-target-apps | List all target apps for an allowed app


# **create_interclient_trust_mapping**
> InterclientTrustMapping create_interclient_trust_mapping(app_id, interclient_trust_mapping_request_body)

Create an allowed app mapping for a target app

Creates a mapping between the target app and an allowed app for interclient SSO using the interclient token

### Example

* Api Key Authentication (apiToken):
* OAuth Authentication (oauth2):

```python
import okta
from okta.models.interclient_trust_mapping import InterclientTrustMapping
from okta.models.interclient_trust_mapping_request_body import InterclientTrustMappingRequestBody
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
    api_instance = okta.ApplicationInterclientTrustMappingsApi(api_client)
    app_id = '0oafxqCAJWWGELFTYASJ' # str | Application ID
    interclient_trust_mapping_request_body = okta.InterclientTrustMappingRequestBody() # InterclientTrustMappingRequestBody | 

    try:
        # Create an allowed app mapping for a target app
        api_response = api_instance.create_interclient_trust_mapping(app_id, interclient_trust_mapping_request_body)
        print("The response of ApplicationInterclientTrustMappingsApi->create_interclient_trust_mapping:\n")
        pprint(api_response)
    except Exception as e:
        print("Exception when calling ApplicationInterclientTrustMappingsApi->create_interclient_trust_mapping: %s\n" % e)
```



### Parameters


Name | Type | Description  | Notes
------------- | ------------- | ------------- | -------------
 **app_id** | **str**| Application ID | 
 **interclient_trust_mapping_request_body** | [**InterclientTrustMappingRequestBody**](InterclientTrustMappingRequestBody.md)|  | 

### Return type

[**InterclientTrustMapping**](InterclientTrustMapping.md)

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
**401** | Unauthorized |  -  |
**403** | Forbidden |  -  |
**429** | Too Many Requests |  -  |

[[Back to top]](#) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to Model list]](../README.md#documentation-for-models) [[Back to README]](../README.md)

# **delete_interclient_trust_mapping**
> delete_interclient_trust_mapping(app_id, allowed_app_id)

Delete an interclient trust mapping

Deletes the mapping between the target app and an allowed app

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
    api_instance = okta.ApplicationInterclientTrustMappingsApi(api_client)
    app_id = '0oafxqCAJWWGELFTYASJ' # str | Application ID
    allowed_app_id = '0oa1elyw9EAkUNUrW0g5' # str | App ID of the allowed app instance to delete mapping from the target app.

    try:
        # Delete an interclient trust mapping
        api_instance.delete_interclient_trust_mapping(app_id, allowed_app_id)
    except Exception as e:
        print("Exception when calling ApplicationInterclientTrustMappingsApi->delete_interclient_trust_mapping: %s\n" % e)
```



### Parameters


Name | Type | Description  | Notes
------------- | ------------- | ------------- | -------------
 **app_id** | **str**| Application ID | 
 **allowed_app_id** | **str**| App ID of the allowed app instance to delete mapping from the target app. | 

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
**429** | Too Many Requests |  -  |

[[Back to top]](#) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to Model list]](../README.md#documentation-for-models) [[Back to README]](../README.md)

# **list_interclient_allowed_applications**
> List[str] list_interclient_allowed_applications(app_id, after=after, limit=limit)

List all allowed apps for a target app

Lists all apps allowed by this app to request interclient SSO using the interclient token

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
    api_instance = okta.ApplicationInterclientTrustMappingsApi(api_client)
    app_id = '0oafxqCAJWWGELFTYASJ' # str | Application ID
    after = 'after_example' # str | The cursor to use for pagination. It is an opaque string that specifies your current location in the list and is obtained from the `Link` response header. See [Pagination](https://developer.okta.com/docs/api/#pagination) and [Link header](https://developer.okta.com/docs/api/#link-header). (optional)
    limit = 20 # int | A limit on the number of objects to return (optional) (default to 20)

    try:
        # List all allowed apps for a target app
        api_response = api_instance.list_interclient_allowed_applications(app_id, after=after, limit=limit)
        print("The response of ApplicationInterclientTrustMappingsApi->list_interclient_allowed_applications:\n")
        pprint(api_response)
    except Exception as e:
        print("Exception when calling ApplicationInterclientTrustMappingsApi->list_interclient_allowed_applications: %s\n" % e)
```



### Parameters


Name | Type | Description  | Notes
------------- | ------------- | ------------- | -------------
 **app_id** | **str**| Application ID | 
 **after** | **str**| The cursor to use for pagination. It is an opaque string that specifies your current location in the list and is obtained from the &#x60;Link&#x60; response header. See [Pagination](https://developer.okta.com/docs/api/#pagination) and [Link header](https://developer.okta.com/docs/api/#link-header). | [optional] 
 **limit** | **int**| A limit on the number of objects to return | [optional] [default to 20]

### Return type

**List[str]**

### Authorization

[apiToken](../README.md#apiToken), [oauth2](../README.md#oauth2)

### HTTP request headers

 - **Content-Type**: Not defined
 - **Accept**: application/json

### HTTP response details

| Status code | Description | Response headers |
|-------------|-------------|------------------|
**200** | Success |  -  |
**401** | Unauthorized |  -  |
**403** | Forbidden |  -  |
**404** | Not Found |  -  |
**429** | Too Many Requests |  -  |

[[Back to top]](#) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to Model list]](../README.md#documentation-for-models) [[Back to README]](../README.md)

# **list_interclient_target_applications**
> List[str] list_interclient_target_applications(app_id, after=after, limit=limit)

List all target apps for an allowed app

Lists all the target apps that allow this app to request interclient SSO using an interclient token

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
    api_instance = okta.ApplicationInterclientTrustMappingsApi(api_client)
    app_id = '0oafxqCAJWWGELFTYASJ' # str | Application ID
    after = 'after_example' # str | The cursor to use for pagination. It is an opaque string that specifies your current location in the list and is obtained from the `Link` response header. See [Pagination](https://developer.okta.com/docs/api/#pagination) and [Link header](https://developer.okta.com/docs/api/#link-header). (optional)
    limit = 20 # int | A limit on the number of objects to return (optional) (default to 20)

    try:
        # List all target apps for an allowed app
        api_response = api_instance.list_interclient_target_applications(app_id, after=after, limit=limit)
        print("The response of ApplicationInterclientTrustMappingsApi->list_interclient_target_applications:\n")
        pprint(api_response)
    except Exception as e:
        print("Exception when calling ApplicationInterclientTrustMappingsApi->list_interclient_target_applications: %s\n" % e)
```



### Parameters


Name | Type | Description  | Notes
------------- | ------------- | ------------- | -------------
 **app_id** | **str**| Application ID | 
 **after** | **str**| The cursor to use for pagination. It is an opaque string that specifies your current location in the list and is obtained from the &#x60;Link&#x60; response header. See [Pagination](https://developer.okta.com/docs/api/#pagination) and [Link header](https://developer.okta.com/docs/api/#link-header). | [optional] 
 **limit** | **int**| A limit on the number of objects to return | [optional] [default to 20]

### Return type

**List[str]**

### Authorization

[apiToken](../README.md#apiToken), [oauth2](../README.md#oauth2)

### HTTP request headers

 - **Content-Type**: Not defined
 - **Accept**: application/json

### HTTP response details

| Status code | Description | Response headers |
|-------------|-------------|------------------|
**200** | Success |  -  |
**401** | Unauthorized |  -  |
**403** | Forbidden |  -  |
**404** | Not Found |  -  |
**429** | Too Many Requests |  -  |

[[Back to top]](#) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to Model list]](../README.md#documentation-for-models) [[Back to README]](../README.md)

