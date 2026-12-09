# okta.OktaManagedUserAccountApi

All URIs are relative to *https://subdomain.okta.com*

Method | HTTP request | Description
------------- | ------------- | -------------
[**create_okta_managed_user_account**](OktaManagedUserAccountApi.md#create_okta_managed_user_account) | **POST** /privileged-access/api/v1/okta-service-accounts | Create an Okta managed user account
[**delete_okta_managed_user_account**](OktaManagedUserAccountApi.md#delete_okta_managed_user_account) | **DELETE** /privileged-access/api/v1/okta-service-accounts/{id} | Delete an Okta managed user account
[**get_okta_managed_user_account**](OktaManagedUserAccountApi.md#get_okta_managed_user_account) | **GET** /privileged-access/api/v1/okta-service-accounts/{id} | Retrieve an Okta managed user account
[**list_okta_managed_user_accounts**](OktaManagedUserAccountApi.md#list_okta_managed_user_accounts) | **GET** /privileged-access/api/v1/okta-service-accounts | List all Okta managed user accounts
[**update_okta_managed_user_account**](OktaManagedUserAccountApi.md#update_okta_managed_user_account) | **PATCH** /privileged-access/api/v1/okta-service-accounts/{id} | Update an Okta managed user account


# **create_okta_managed_user_account**
> OktaManagedUserAccountResponse create_okta_managed_user_account(body)

Create an Okta managed user account

Creates a new Okta managed user account for managing a Universal Directory user as a service account.  You must specify an existing Okta user in your org with the `oktaUserId` request parameter.

### Example

* Api Key Authentication (apiToken):
* OAuth Authentication (oauth2):

```python
import okta
from okta.models.okta_managed_user_account_request import OktaManagedUserAccountRequest
from okta.models.okta_managed_user_account_response import OktaManagedUserAccountResponse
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
    api_instance = okta.OktaManagedUserAccountApi(api_client)
    body = okta.OktaManagedUserAccountRequest() # OktaManagedUserAccountRequest | 

    try:
        # Create an Okta managed user account
        api_response = api_instance.create_okta_managed_user_account(body)
        print("The response of OktaManagedUserAccountApi->create_okta_managed_user_account:\n")
        pprint(api_response)
    except Exception as e:
        print("Exception when calling OktaManagedUserAccountApi->create_okta_managed_user_account: %s\n" % e)
```



### Parameters


Name | Type | Description  | Notes
------------- | ------------- | ------------- | -------------
 **body** | [**OktaManagedUserAccountRequest**](OktaManagedUserAccountRequest.md)|  | 

### Return type

[**OktaManagedUserAccountResponse**](OktaManagedUserAccountResponse.md)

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
**404** | Not Found |  -  |
**429** | Too Many Requests |  -  |

[[Back to top]](#) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to Model list]](../README.md#documentation-for-models) [[Back to README]](../README.md)

# **delete_okta_managed_user_account**
> delete_okta_managed_user_account(id)

Delete an Okta managed user account

Deletes an Okta managed user account specified by ID.  This operation removes the service account management for the Okta user, suspends the underlying Okta user account, but doesn't delete the user from Universal Directory.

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
    api_instance = okta.OktaManagedUserAccountApi(api_client)
    id = 'a747a818-a4c4-4446-8a87-704216495a08' # str | ID of an existing Okta managed user account

    try:
        # Delete an Okta managed user account
        api_instance.delete_okta_managed_user_account(id)
    except Exception as e:
        print("Exception when calling OktaManagedUserAccountApi->delete_okta_managed_user_account: %s\n" % e)
```



### Parameters


Name | Type | Description  | Notes
------------- | ------------- | ------------- | -------------
 **id** | **str**| ID of an existing Okta managed user account | 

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

# **get_okta_managed_user_account**
> OktaManagedUserAccountResponse get_okta_managed_user_account(id)

Retrieve an Okta managed user account

Retrieves an Okta managed user account specified by ID

### Example

* Api Key Authentication (apiToken):
* OAuth Authentication (oauth2):

```python
import okta
from okta.models.okta_managed_user_account_response import OktaManagedUserAccountResponse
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
    api_instance = okta.OktaManagedUserAccountApi(api_client)
    id = 'a747a818-a4c4-4446-8a87-704216495a08' # str | ID of an existing Okta managed user account

    try:
        # Retrieve an Okta managed user account
        api_response = api_instance.get_okta_managed_user_account(id)
        print("The response of OktaManagedUserAccountApi->get_okta_managed_user_account:\n")
        pprint(api_response)
    except Exception as e:
        print("Exception when calling OktaManagedUserAccountApi->get_okta_managed_user_account: %s\n" % e)
```



### Parameters


Name | Type | Description  | Notes
------------- | ------------- | ------------- | -------------
 **id** | **str**| ID of an existing Okta managed user account | 

### Return type

[**OktaManagedUserAccountResponse**](OktaManagedUserAccountResponse.md)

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
**403** | Forbidden |  -  |
**404** | Not Found |  -  |
**429** | Too Many Requests |  -  |

[[Back to top]](#) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to Model list]](../README.md#documentation-for-models) [[Back to README]](../README.md)

# **list_okta_managed_user_accounts**
> List[OktaManagedUserAccountResponse] list_okta_managed_user_accounts(limit=limit, after=after, match=match)

List all Okta managed user accounts

Lists all Okta managed user accounts in your org.  Use the `match` parameter to search for accounts where the account name (`name`) or username (`username`) contains the specified value.

### Example

* Api Key Authentication (apiToken):
* OAuth Authentication (oauth2):

```python
import okta
from okta.models.okta_managed_user_account_response import OktaManagedUserAccountResponse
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
    api_instance = okta.OktaManagedUserAccountApi(api_client)
    limit = 20 # int | A limit on the number of objects to return (optional) (default to 20)
    after = 'after_example' # str | The cursor to use for pagination. It is an opaque string that specifies your current location in the list and is obtained from the `Link` response header. See [Pagination](https://developer.okta.com/docs/api/#pagination) and [Link header](https://developer.okta.com/docs/api/#link-header). (optional)
    match = 'admin' # str | Searches for Okta managed user accounts where the account name (`name`) or username (`username`) contains the given value (optional)

    try:
        # List all Okta managed user accounts
        api_response = api_instance.list_okta_managed_user_accounts(limit=limit, after=after, match=match)
        print("The response of OktaManagedUserAccountApi->list_okta_managed_user_accounts:\n")
        pprint(api_response)
    except Exception as e:
        print("Exception when calling OktaManagedUserAccountApi->list_okta_managed_user_accounts: %s\n" % e)
```



### Parameters


Name | Type | Description  | Notes
------------- | ------------- | ------------- | -------------
 **limit** | **int**| A limit on the number of objects to return | [optional] [default to 20]
 **after** | **str**| The cursor to use for pagination. It is an opaque string that specifies your current location in the list and is obtained from the &#x60;Link&#x60; response header. See [Pagination](https://developer.okta.com/docs/api/#pagination) and [Link header](https://developer.okta.com/docs/api/#link-header). | [optional] 
 **match** | **str**| Searches for Okta managed user accounts where the account name (&#x60;name&#x60;) or username (&#x60;username&#x60;) contains the given value | [optional] 

### Return type

[**List[OktaManagedUserAccountResponse]**](OktaManagedUserAccountResponse.md)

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
**403** | Forbidden |  -  |
**429** | Too Many Requests |  -  |

[[Back to top]](#) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to Model list]](../README.md#documentation-for-models) [[Back to README]](../README.md)

# **update_okta_managed_user_account**
> OktaManagedUserAccountResponse update_okta_managed_user_account(id, body=body)

Update an Okta managed user account

Updates an existing Okta managed user account specified by ID.  You can only update the `name`, `description`, `ownerUserIds`, and `ownerGroupIds` properties.

### Example

* Api Key Authentication (apiToken):
* OAuth Authentication (oauth2):

```python
import okta
from okta.models.okta_managed_user_account_for_update import OktaManagedUserAccountForUpdate
from okta.models.okta_managed_user_account_response import OktaManagedUserAccountResponse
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
    api_instance = okta.OktaManagedUserAccountApi(api_client)
    id = 'a747a818-a4c4-4446-8a87-704216495a08' # str | ID of an existing Okta managed user account
    body = okta.OktaManagedUserAccountForUpdate() # OktaManagedUserAccountForUpdate |  (optional)

    try:
        # Update an Okta managed user account
        api_response = api_instance.update_okta_managed_user_account(id, body=body)
        print("The response of OktaManagedUserAccountApi->update_okta_managed_user_account:\n")
        pprint(api_response)
    except Exception as e:
        print("Exception when calling OktaManagedUserAccountApi->update_okta_managed_user_account: %s\n" % e)
```



### Parameters


Name | Type | Description  | Notes
------------- | ------------- | ------------- | -------------
 **id** | **str**| ID of an existing Okta managed user account | 
 **body** | [**OktaManagedUserAccountForUpdate**](OktaManagedUserAccountForUpdate.md)|  | [optional] 

### Return type

[**OktaManagedUserAccountResponse**](OktaManagedUserAccountResponse.md)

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

