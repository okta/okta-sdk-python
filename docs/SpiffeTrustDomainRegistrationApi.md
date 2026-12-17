# okta.SpiffeTrustDomainRegistrationApi

All URIs are relative to *https://subdomain.okta.com*

Method | HTTP request | Description
------------- | ------------- | -------------
[**create_spiffe_trust_domain_registration**](SpiffeTrustDomainRegistrationApi.md#create_spiffe_trust_domain_registration) | **POST** /spiffe/api/v1/trust-domains | Create a SPIFFE trust domain registration
[**delete_spiffe_trust_domain_registration**](SpiffeTrustDomainRegistrationApi.md#delete_spiffe_trust_domain_registration) | **DELETE** /spiffe/api/v1/trust-domains/{id} | Delete a SPIFFE trust domain registration
[**get_spiffe_trust_domain_registration**](SpiffeTrustDomainRegistrationApi.md#get_spiffe_trust_domain_registration) | **GET** /spiffe/api/v1/trust-domains/{id} | Retrieve a SPIFFE trust domain registration
[**list_spiffe_trust_domain_registrations**](SpiffeTrustDomainRegistrationApi.md#list_spiffe_trust_domain_registrations) | **GET** /spiffe/api/v1/trust-domains | List all SPIFFE trust domain registrations
[**replace_spiffe_trust_domain_registration**](SpiffeTrustDomainRegistrationApi.md#replace_spiffe_trust_domain_registration) | **PUT** /spiffe/api/v1/trust-domains/{id} | Replace a SPIFFE trust domain registration


# **create_spiffe_trust_domain_registration**
> SpiffeTrustDomainRegistration create_spiffe_trust_domain_registration(spiffe_trust_domain_registration)

Create a SPIFFE trust domain registration

Creates a SPIFFE trust domain registration, which lets workloads under that trust domain authenticate against your org using SPIFFE JWT-SVIDs.  If a registration for the specified `trustDomain` already exists in the org, the request fails with `409 Conflict`. To change the `bundleUrl` of an existing registration, use the PUT endpoint. To replace the trust domain itself, ensure that you delete the existing registration first.  > **Note:** You can create up to 100 SPIFFE trust domain registrations per org. If your org already has the maximum number of registrations, the request fails with `409 Conflict`. Delete a registration that you no longer need before you create a new one.

### Example

* Api Key Authentication (apiToken):
* OAuth Authentication (oauth2):

```python
import okta
from okta.models.spiffe_trust_domain_registration import SpiffeTrustDomainRegistration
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
    api_instance = okta.SpiffeTrustDomainRegistrationApi(api_client)
    spiffe_trust_domain_registration = okta.SpiffeTrustDomainRegistration() # SpiffeTrustDomainRegistration | 

    try:
        # Create a SPIFFE trust domain registration
        api_response = api_instance.create_spiffe_trust_domain_registration(spiffe_trust_domain_registration)
        print("The response of SpiffeTrustDomainRegistrationApi->create_spiffe_trust_domain_registration:\n")
        pprint(api_response)
    except Exception as e:
        print("Exception when calling SpiffeTrustDomainRegistrationApi->create_spiffe_trust_domain_registration: %s\n" % e)
```



### Parameters


Name | Type | Description  | Notes
------------- | ------------- | ------------- | -------------
 **spiffe_trust_domain_registration** | [**SpiffeTrustDomainRegistration**](SpiffeTrustDomainRegistration.md)|  | 

### Return type

[**SpiffeTrustDomainRegistration**](SpiffeTrustDomainRegistration.md)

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
**409** | Conflict |  -  |
**429** | Too Many Requests |  -  |

[[Back to top]](#) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to Model list]](../README.md#documentation-for-models) [[Back to README]](../README.md)

# **delete_spiffe_trust_domain_registration**
> delete_spiffe_trust_domain_registration(id)

Delete a SPIFFE trust domain registration

Deletes a SPIFFE trust domain registration. Workloads under the deleted trust domain can no longer authenticate using SPIFFE JWT-SVIDs.  A trust domain can only be deleted if no SPIFFE ID containing that trust domain is registered with any app in your org. If any app still has a `spiffe_id` under this trust domain configured, the DELETE request fails with `409 Conflict`.  Remove the trust domain from those apps by following these steps: 1. Changing `token_endpoint_auth_method` from `spiffe_jwt`. 2. Delete the apps, or re-register them under a different trust domain. 3. Delete the trust domain registration.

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
    api_instance = okta.SpiffeTrustDomainRegistrationApi(api_client)
    id = 'std00000000000000000' # str | Unique ID of the SPIFFE trust domain registration

    try:
        # Delete a SPIFFE trust domain registration
        api_instance.delete_spiffe_trust_domain_registration(id)
    except Exception as e:
        print("Exception when calling SpiffeTrustDomainRegistrationApi->delete_spiffe_trust_domain_registration: %s\n" % e)
```



### Parameters


Name | Type | Description  | Notes
------------- | ------------- | ------------- | -------------
 **id** | **str**| Unique ID of the SPIFFE trust domain registration | 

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
**409** | Conflict |  -  |
**429** | Too Many Requests |  -  |

[[Back to top]](#) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to Model list]](../README.md#documentation-for-models) [[Back to README]](../README.md)

# **get_spiffe_trust_domain_registration**
> SpiffeTrustDomainRegistration get_spiffe_trust_domain_registration(id)

Retrieve a SPIFFE trust domain registration

Retrieves a SPIFFE trust domain registration by ID

### Example

* Api Key Authentication (apiToken):
* OAuth Authentication (oauth2):

```python
import okta
from okta.models.spiffe_trust_domain_registration import SpiffeTrustDomainRegistration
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
    api_instance = okta.SpiffeTrustDomainRegistrationApi(api_client)
    id = 'std00000000000000000' # str | Unique ID of the SPIFFE trust domain registration

    try:
        # Retrieve a SPIFFE trust domain registration
        api_response = api_instance.get_spiffe_trust_domain_registration(id)
        print("The response of SpiffeTrustDomainRegistrationApi->get_spiffe_trust_domain_registration:\n")
        pprint(api_response)
    except Exception as e:
        print("Exception when calling SpiffeTrustDomainRegistrationApi->get_spiffe_trust_domain_registration: %s\n" % e)
```



### Parameters


Name | Type | Description  | Notes
------------- | ------------- | ------------- | -------------
 **id** | **str**| Unique ID of the SPIFFE trust domain registration | 

### Return type

[**SpiffeTrustDomainRegistration**](SpiffeTrustDomainRegistration.md)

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

# **list_spiffe_trust_domain_registrations**
> List[SpiffeTrustDomainRegistration] list_spiffe_trust_domain_registrations(search=search, limit=limit, after=after)

List all SPIFFE trust domain registrations

Lists all SPIFFE trust domain registrations in the org

### Example

* Api Key Authentication (apiToken):
* OAuth Authentication (oauth2):

```python
import okta
from okta.models.spiffe_trust_domain_registration import SpiffeTrustDomainRegistration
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
    api_instance = okta.SpiffeTrustDomainRegistrationApi(api_client)
    search = 'trustDomain eq \"example.org\"' # str | A SCIM filter expression that filters the results. The only supported attribute for filtering is `trustDomain`. See the following example of a filter expression: (optional)
    limit = 20 # int | A limit on the number of objects to return (optional) (default to 20)
    after = 'after_example' # str | The cursor to use for pagination. It is an opaque string that specifies your current location in the list and is obtained from the `Link` response header. See [Pagination](https://developer.okta.com/docs/api/#pagination) and [Link header](https://developer.okta.com/docs/api/#link-header). (optional)

    try:
        # List all SPIFFE trust domain registrations
        api_response = api_instance.list_spiffe_trust_domain_registrations(search=search, limit=limit, after=after)
        print("The response of SpiffeTrustDomainRegistrationApi->list_spiffe_trust_domain_registrations:\n")
        pprint(api_response)
    except Exception as e:
        print("Exception when calling SpiffeTrustDomainRegistrationApi->list_spiffe_trust_domain_registrations: %s\n" % e)
```



### Parameters


Name | Type | Description  | Notes
------------- | ------------- | ------------- | -------------
 **search** | **str**| A SCIM filter expression that filters the results. The only supported attribute for filtering is &#x60;trustDomain&#x60;. See the following example of a filter expression: | [optional] 
 **limit** | **int**| A limit on the number of objects to return | [optional] [default to 20]
 **after** | **str**| The cursor to use for pagination. It is an opaque string that specifies your current location in the list and is obtained from the &#x60;Link&#x60; response header. See [Pagination](https://developer.okta.com/docs/api/#pagination) and [Link header](https://developer.okta.com/docs/api/#link-header). | [optional] 

### Return type

[**List[SpiffeTrustDomainRegistration]**](SpiffeTrustDomainRegistration.md)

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

# **replace_spiffe_trust_domain_registration**
> SpiffeTrustDomainRegistration replace_spiffe_trust_domain_registration(id, spiffe_trust_domain_registration)

Replace a SPIFFE trust domain registration

Replaces the `bundleUrl` of a SPIFFE trust domain registration. `trustDomain` is immutable and can't be changed after it's created. To change it, you must delete the existing registration and create a new one.

### Example

* Api Key Authentication (apiToken):
* OAuth Authentication (oauth2):

```python
import okta
from okta.models.spiffe_trust_domain_registration import SpiffeTrustDomainRegistration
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
    api_instance = okta.SpiffeTrustDomainRegistrationApi(api_client)
    id = 'std00000000000000000' # str | Unique ID of the SPIFFE trust domain registration
    spiffe_trust_domain_registration = okta.SpiffeTrustDomainRegistration() # SpiffeTrustDomainRegistration | 

    try:
        # Replace a SPIFFE trust domain registration
        api_response = api_instance.replace_spiffe_trust_domain_registration(id, spiffe_trust_domain_registration)
        print("The response of SpiffeTrustDomainRegistrationApi->replace_spiffe_trust_domain_registration:\n")
        pprint(api_response)
    except Exception as e:
        print("Exception when calling SpiffeTrustDomainRegistrationApi->replace_spiffe_trust_domain_registration: %s\n" % e)
```



### Parameters


Name | Type | Description  | Notes
------------- | ------------- | ------------- | -------------
 **id** | **str**| Unique ID of the SPIFFE trust domain registration | 
 **spiffe_trust_domain_registration** | [**SpiffeTrustDomainRegistration**](SpiffeTrustDomainRegistration.md)|  | 

### Return type

[**SpiffeTrustDomainRegistration**](SpiffeTrustDomainRegistration.md)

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

