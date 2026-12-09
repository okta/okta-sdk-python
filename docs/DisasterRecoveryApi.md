# okta.DisasterRecoveryApi

All URIs are relative to *https://subdomain.okta.com*

Method | HTTP request | Description
------------- | ------------- | -------------
[**get_dr_status**](DisasterRecoveryApi.md#get_dr_status) | **GET** /api/v1/dr/status | Retrieve the disaster recovery status for all domains
[**get_dr_status_for_domain**](DisasterRecoveryApi.md#get_dr_status_for_domain) | **GET** /api/v1/dr/status/{domain} | Retrieve the disaster recovery status for a domain
[**start_org_failback**](DisasterRecoveryApi.md#start_org_failback) | **POST** /api/v1/dr/failback | Start the failback of your org
[**start_org_failover**](DisasterRecoveryApi.md#start_org_failover) | **POST** /api/v1/dr/failover | Start the failover of your org


# **get_dr_status**
> GetDRStatus200Response get_dr_status()

Retrieve the disaster recovery status for all domains

Retrieves the failover or failback status for all the domains for your org

### Example

* OAuth Authentication (oauth2):

```python
import okta
from okta.models.get_dr_status200_response import GetDRStatus200Response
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

configuration.access_token = os.environ["ACCESS_TOKEN"]

# Enter a context with an instance of the API client
with okta.ApiClient(configuration) as api_client:
    # Create an instance of the API class
    api_instance = okta.DisasterRecoveryApi(api_client)

    try:
        # Retrieve the disaster recovery status for all domains
        api_response = api_instance.get_dr_status()
        print("The response of DisasterRecoveryApi->get_dr_status:\n")
        pprint(api_response)
    except Exception as e:
        print("Exception when calling DisasterRecoveryApi->get_dr_status: %s\n" % e)
```



### Parameters

This endpoint does not need any parameter.

### Return type

[**GetDRStatus200Response**](GetDRStatus200Response.md)

### Authorization

[oauth2](../README.md#oauth2)

### HTTP request headers

 - **Content-Type**: Not defined
 - **Accept**: application/json

### HTTP response details

| Status code | Description | Response headers |
|-------------|-------------|------------------|
**200** | OK |  * Link - A link to the next page of responses <br>  |
**400** | Bad Request |  -  |
**401** | Unauthorized |  -  |
**403** | Forbidden |  -  |
**429** | Too Many Requests |  -  |
**500** | Internal Server Error |  -  |

[[Back to top]](#) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to Model list]](../README.md#documentation-for-models) [[Back to README]](../README.md)

# **get_dr_status_for_domain**
> GetDRStatus200Response get_dr_status_for_domain(domain)

Retrieve the disaster recovery status for a domain

Retrieves the failover or failback status for the domain specified in the request path

### Example

* OAuth Authentication (oauth2):

```python
import okta
from okta.models.get_dr_status200_response import GetDRStatus200Response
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

configuration.access_token = os.environ["ACCESS_TOKEN"]

# Enter a context with an instance of the API client
with okta.ApiClient(configuration) as api_client:
    # Create an instance of the API class
    api_instance = okta.DisasterRecoveryApi(api_client)
    domain = 'domain_example' # str | The Okta domain name of your org or one of your custom domains

    try:
        # Retrieve the disaster recovery status for a domain
        api_response = api_instance.get_dr_status_for_domain(domain)
        print("The response of DisasterRecoveryApi->get_dr_status_for_domain:\n")
        pprint(api_response)
    except Exception as e:
        print("Exception when calling DisasterRecoveryApi->get_dr_status_for_domain: %s\n" % e)
```



### Parameters


Name | Type | Description  | Notes
------------- | ------------- | ------------- | -------------
 **domain** | **str**| The Okta domain name of your org or one of your custom domains | 

### Return type

[**GetDRStatus200Response**](GetDRStatus200Response.md)

### Authorization

[oauth2](../README.md#oauth2)

### HTTP request headers

 - **Content-Type**: Not defined
 - **Accept**: application/json

### HTTP response details

| Status code | Description | Response headers |
|-------------|-------------|------------------|
**200** | OK |  * Link - A link to the next page of responses <br>  |
**400** | Bad Request |  -  |
**401** | Unauthorized |  -  |
**403** | Forbidden |  -  |
**429** | Too Many Requests |  -  |
**500** | Internal Server Error |  -  |

[[Back to top]](#) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to Model list]](../README.md#documentation-for-models) [[Back to README]](../README.md)

# **start_org_failback**
> StartOrgFailback200Response start_org_failback(start_org_failback_request=start_org_failback_request)

Start the failback of your org

Starts the failback of your org

### Example

* OAuth Authentication (oauth2):

```python
import okta
from okta.models.start_org_failback200_response import StartOrgFailback200Response
from okta.models.start_org_failback_request import StartOrgFailbackRequest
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

configuration.access_token = os.environ["ACCESS_TOKEN"]

# Enter a context with an instance of the API client
with okta.ApiClient(configuration) as api_client:
    # Create an instance of the API class
    api_instance = okta.DisasterRecoveryApi(api_client)
    start_org_failback_request = {"domains":["yourOktaDomain.okta.com"]} # StartOrgFailbackRequest | The request body is optional. You can specify a domain to failback, an empty object (`{}`), or no payload. (optional)

    try:
        # Start the failback of your org
        api_response = api_instance.start_org_failback(start_org_failback_request=start_org_failback_request)
        print("The response of DisasterRecoveryApi->start_org_failback:\n")
        pprint(api_response)
    except Exception as e:
        print("Exception when calling DisasterRecoveryApi->start_org_failback: %s\n" % e)
```



### Parameters


Name | Type | Description  | Notes
------------- | ------------- | ------------- | -------------
 **start_org_failback_request** | [**StartOrgFailbackRequest**](StartOrgFailbackRequest.md)| The request body is optional. You can specify a domain to failback, an empty object (&#x60;{}&#x60;), or no payload. | [optional] 

### Return type

[**StartOrgFailback200Response**](StartOrgFailback200Response.md)

### Authorization

[oauth2](../README.md#oauth2)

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
**500** | Internal Server Error |  -  |

[[Back to top]](#) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to Model list]](../README.md#documentation-for-models) [[Back to README]](../README.md)

# **start_org_failover**
> StartOrgFailover200Response start_org_failover(start_org_failover_request=start_org_failover_request)

Start the failover of your org

Starts the failover of your org

### Example

* OAuth Authentication (oauth2):

```python
import okta
from okta.models.start_org_failover200_response import StartOrgFailover200Response
from okta.models.start_org_failover_request import StartOrgFailoverRequest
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

configuration.access_token = os.environ["ACCESS_TOKEN"]

# Enter a context with an instance of the API client
with okta.ApiClient(configuration) as api_client:
    # Create an instance of the API class
    api_instance = okta.DisasterRecoveryApi(api_client)
    start_org_failover_request = {"domains":["yourOktaDomain.okta.com"]} # StartOrgFailoverRequest | The request body is optional. You can specify a domain to failover, an empty object (`{}`), or no payload. (optional)

    try:
        # Start the failover of your org
        api_response = api_instance.start_org_failover(start_org_failover_request=start_org_failover_request)
        print("The response of DisasterRecoveryApi->start_org_failover:\n")
        pprint(api_response)
    except Exception as e:
        print("Exception when calling DisasterRecoveryApi->start_org_failover: %s\n" % e)
```



### Parameters


Name | Type | Description  | Notes
------------- | ------------- | ------------- | -------------
 **start_org_failover_request** | [**StartOrgFailoverRequest**](StartOrgFailoverRequest.md)| The request body is optional. You can specify a domain to failover, an empty object (&#x60;{}&#x60;), or no payload. | [optional] 

### Return type

[**StartOrgFailover200Response**](StartOrgFailover200Response.md)

### Authorization

[oauth2](../README.md#oauth2)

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
**500** | Internal Server Error |  -  |

[[Back to top]](#) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to Model list]](../README.md#documentation-for-models) [[Back to README]](../README.md)

