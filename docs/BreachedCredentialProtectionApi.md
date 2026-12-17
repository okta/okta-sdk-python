# okta.BreachedCredentialProtectionApi

All URIs are relative to *https://subdomain.okta.com*

Method | HTTP request | Description
------------- | ------------- | -------------
[**get_breached_credential_protection_configuration**](BreachedCredentialProtectionApi.md#get_breached_credential_protection_configuration) | **GET** /api/v1/breached-credential-protection/configuration | Retrieve the breached credential protection configuration
[**replace_breached_credential_protection_configuration**](BreachedCredentialProtectionApi.md#replace_breached_credential_protection_configuration) | **PUT** /api/v1/breached-credential-protection/configuration | Replace the breached credential protection configuration


# **get_breached_credential_protection_configuration**
> BreachedCredentialProtectionConfiguration get_breached_credential_protection_configuration()

Retrieve the breached credential protection configuration

Retrieves the breached credential protection configuration for your org  > **Note:** This API is only available to orgs with Identity Threat Protection enabled.

### Example

* Api Key Authentication (apiToken):
* OAuth Authentication (oauth2):

```python
import okta
from okta.models.breached_credential_protection_configuration import BreachedCredentialProtectionConfiguration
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
    api_instance = okta.BreachedCredentialProtectionApi(api_client)

    try:
        # Retrieve the breached credential protection configuration
        api_response = api_instance.get_breached_credential_protection_configuration()
        print("The response of BreachedCredentialProtectionApi->get_breached_credential_protection_configuration:\n")
        pprint(api_response)
    except Exception as e:
        print("Exception when calling BreachedCredentialProtectionApi->get_breached_credential_protection_configuration: %s\n" % e)
```



### Parameters

This endpoint does not need any parameter.

### Return type

[**BreachedCredentialProtectionConfiguration**](BreachedCredentialProtectionConfiguration.md)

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

# **replace_breached_credential_protection_configuration**
> BreachedCredentialProtectionConfiguration replace_breached_credential_protection_configuration(breached_credential_protection_configuration)

Replace the breached credential protection configuration

Replaces the breached credential protection configuration for your org  > **Note:** This API is only available to orgs with Identity Threat Protection enabled.

### Example

* Api Key Authentication (apiToken):
* OAuth Authentication (oauth2):

```python
import okta
from okta.models.breached_credential_protection_configuration import BreachedCredentialProtectionConfiguration
from okta.models.breached_credential_protection_configuration_request import BreachedCredentialProtectionConfigurationRequest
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
    api_instance = okta.BreachedCredentialProtectionApi(api_client)
    breached_credential_protection_configuration = okta.BreachedCredentialProtectionConfigurationRequest() # BreachedCredentialProtectionConfigurationRequest | 

    try:
        # Replace the breached credential protection configuration
        api_response = api_instance.replace_breached_credential_protection_configuration(breached_credential_protection_configuration)
        print("The response of BreachedCredentialProtectionApi->replace_breached_credential_protection_configuration:\n")
        pprint(api_response)
    except Exception as e:
        print("Exception when calling BreachedCredentialProtectionApi->replace_breached_credential_protection_configuration: %s\n" % e)
```



### Parameters


Name | Type | Description  | Notes
------------- | ------------- | ------------- | -------------
 **breached_credential_protection_configuration** | [**BreachedCredentialProtectionConfigurationRequest**](BreachedCredentialProtectionConfigurationRequest.md)|  | 

### Return type

[**BreachedCredentialProtectionConfiguration**](BreachedCredentialProtectionConfiguration.md)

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
**429** | Too Many Requests |  -  |

[[Back to top]](#) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to Model list]](../README.md#documentation-for-models) [[Back to README]](../README.md)

