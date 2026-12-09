# okta.BotProtectionApi

All URIs are relative to *https://subdomain.okta.com*

Method | HTTP request | Description
------------- | ------------- | -------------
[**get_bot_protection_configuration**](BotProtectionApi.md#get_bot_protection_configuration) | **GET** /api/v1/bot-protection/configuration | Retrieve the bot protection configuration
[**update_bot_protection_configuration**](BotProtectionApi.md#update_bot_protection_configuration) | **POST** /api/v1/bot-protection/configuration | Update the bot protection configuration


# **get_bot_protection_configuration**
> BotProtectionConfiguration get_bot_protection_configuration()

Retrieve the bot protection configuration

Retrieves the bot protection configuration for your org

### Example

* Api Key Authentication (apiToken):
* OAuth Authentication (oauth2):

```python
import okta
from okta.models.bot_protection_configuration import BotProtectionConfiguration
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
    api_instance = okta.BotProtectionApi(api_client)

    try:
        # Retrieve the bot protection configuration
        api_response = api_instance.get_bot_protection_configuration()
        print("The response of BotProtectionApi->get_bot_protection_configuration:\n")
        pprint(api_response)
    except Exception as e:
        print("Exception when calling BotProtectionApi->get_bot_protection_configuration: %s\n" % e)
```



### Parameters

This endpoint does not need any parameter.

### Return type

[**BotProtectionConfiguration**](BotProtectionConfiguration.md)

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

# **update_bot_protection_configuration**
> BotProtectionConfiguration update_bot_protection_configuration(bot_protection_configuration)

Update the bot protection configuration

Updates the bot protection configuration for your org

### Example

* Api Key Authentication (apiToken):
* OAuth Authentication (oauth2):

```python
import okta
from okta.models.bot_protection_configuration import BotProtectionConfiguration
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
    api_instance = okta.BotProtectionApi(api_client)
    bot_protection_configuration = okta.BotProtectionConfiguration() # BotProtectionConfiguration | 

    try:
        # Update the bot protection configuration
        api_response = api_instance.update_bot_protection_configuration(bot_protection_configuration)
        print("The response of BotProtectionApi->update_bot_protection_configuration:\n")
        pprint(api_response)
    except Exception as e:
        print("Exception when calling BotProtectionApi->update_bot_protection_configuration: %s\n" % e)
```



### Parameters


Name | Type | Description  | Notes
------------- | ------------- | ------------- | -------------
 **bot_protection_configuration** | [**BotProtectionConfiguration**](BotProtectionConfiguration.md)|  | 

### Return type

[**BotProtectionConfiguration**](BotProtectionConfiguration.md)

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

