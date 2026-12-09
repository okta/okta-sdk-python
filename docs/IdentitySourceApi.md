# okta.IdentitySourceApi

All URIs are relative to *https://subdomain.okta.com*

Method | HTTP request | Description
------------- | ------------- | -------------
[**create_identity_source_groups**](IdentitySourceApi.md#create_identity_source_groups) | **POST** /api/v1/identity-sources/{identitySourceId}/groups | Create an identity source group
[**create_identity_source_groups_memberships**](IdentitySourceApi.md#create_identity_source_groups_memberships) | **POST** /api/v1/identity-sources/{identitySourceId}/groups/{groupOrExternalId}/membership | Create the memberships for the given identity source group
[**create_identity_source_user**](IdentitySourceApi.md#create_identity_source_user) | **POST** /api/v1/identity-sources/{identitySourceId}/users | Create an identity source user
[**delete_identity_source_group**](IdentitySourceApi.md#delete_identity_source_group) | **DELETE** /api/v1/identity-sources/{identitySourceId}/groups/{groupOrExternalId} | Delete an identity source group
[**delete_identity_source_group_memberships**](IdentitySourceApi.md#delete_identity_source_group_memberships) | **DELETE** /api/v1/identity-sources/{identitySourceId}/groups/{groupOrExternalId}/membership/{memberExternalId} | Delete the memberships for the specified identity source group
[**delete_identity_source_user**](IdentitySourceApi.md#delete_identity_source_user) | **DELETE** /api/v1/identity-sources/{identitySourceId}/users/{externalId} | Delete an identity source user
[**get_identity_source_group**](IdentitySourceApi.md#get_identity_source_group) | **GET** /api/v1/identity-sources/{identitySourceId}/groups/{groupOrExternalId} | Retrieve an identity source group
[**get_identity_source_group_memberships**](IdentitySourceApi.md#get_identity_source_group_memberships) | **GET** /api/v1/identity-sources/{identitySourceId}/groups/{groupOrExternalId}/membership | Retrieve the memberships for the given identity source group
[**get_identity_source_user**](IdentitySourceApi.md#get_identity_source_user) | **GET** /api/v1/identity-sources/{identitySourceId}/users/{externalId} | Retrieve an identity source user
[**replace_existing_identity_source_user**](IdentitySourceApi.md#replace_existing_identity_source_user) | **PUT** /api/v1/identity-sources/{identitySourceId}/users/{externalId} | Replace an existing identity source user
[**update_identity_source_groups**](IdentitySourceApi.md#update_identity_source_groups) | **POST** /api/v1/identity-sources/{identitySourceId}/groups/{groupOrExternalId} | Update an identity source group
[**update_identity_source_users**](IdentitySourceApi.md#update_identity_source_users) | **PATCH** /api/v1/identity-sources/{identitySourceId}/users/{externalId} | Update an identity source user
[**upload_identity_source_data_for_delete**](IdentitySourceApi.md#upload_identity_source_data_for_delete) | **POST** /api/v1/identity-sources/{identitySourceId}/sessions/{sessionId}/bulk-delete | Upload the data to be deleted in Okta
[**upload_identity_source_data_for_upsert**](IdentitySourceApi.md#upload_identity_source_data_for_upsert) | **POST** /api/v1/identity-sources/{identitySourceId}/sessions/{sessionId}/bulk-upsert | Upload the data to be upserted in Okta
[**upload_identity_source_devices_for_delete**](IdentitySourceApi.md#upload_identity_source_devices_for_delete) | **POST** /api/v1/identity-sources/{identitySourceId}/sessions/{sessionId}/bulk-devices-delete | Upload the device external IDs to be deleted in Okta
[**upload_identity_source_devices_for_upsert**](IdentitySourceApi.md#upload_identity_source_devices_for_upsert) | **POST** /api/v1/identity-sources/{identitySourceId}/sessions/{sessionId}/bulk-devices-upsert | Upload the device profiles to be upserted in Okta
[**upload_identity_source_group_memberships_for_delete**](IdentitySourceApi.md#upload_identity_source_group_memberships_for_delete) | **POST** /api/v1/identity-sources/{identitySourceId}/sessions/{sessionId}/bulk-group-memberships-delete | Upload the group memberships to be deleted in Okta
[**upload_identity_source_group_memberships_for_upsert**](IdentitySourceApi.md#upload_identity_source_group_memberships_for_upsert) | **POST** /api/v1/identity-sources/{identitySourceId}/sessions/{sessionId}/bulk-group-memberships-upsert | Upload the group memberships to be upserted in Okta
[**upload_identity_source_groups_data_for_delete**](IdentitySourceApi.md#upload_identity_source_groups_data_for_delete) | **POST** /api/v1/identity-sources/{identitySourceId}/sessions/{sessionId}/bulk-groups-delete | Upload the group external IDs to be deleted in Okta
[**upload_identity_source_groups_for_upsert**](IdentitySourceApi.md#upload_identity_source_groups_for_upsert) | **POST** /api/v1/identity-sources/{identitySourceId}/sessions/{sessionId}/bulk-groups-upsert | Upload the group profiles without memberships to be upserted in Okta


# **create_identity_source_groups**
> GroupsResponseSchema create_identity_source_groups(identity_source_id, groups_request_schema=groups_request_schema)

Create an identity source group

Creates a group in an identity source for the given identity source instance

### Example

* Api Key Authentication (apiToken):
* OAuth Authentication (oauth2):

```python
import okta
from okta.models.groups_request_schema import GroupsRequestSchema
from okta.models.groups_response_schema import GroupsResponseSchema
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
    api_instance = okta.IdentitySourceApi(api_client)
    identity_source_id = '0oa3l6l6WK6h0R0QW0g4' # str | The ID of the identity source for which the session is created
    groups_request_schema = okta.GroupsRequestSchema() # GroupsRequestSchema |  (optional)

    try:
        # Create an identity source group
        api_response = api_instance.create_identity_source_groups(identity_source_id, groups_request_schema=groups_request_schema)
        print("The response of IdentitySourceApi->create_identity_source_groups:\n")
        pprint(api_response)
    except Exception as e:
        print("Exception when calling IdentitySourceApi->create_identity_source_groups: %s\n" % e)
```



### Parameters


Name | Type | Description  | Notes
------------- | ------------- | ------------- | -------------
 **identity_source_id** | **str**| The ID of the identity source for which the session is created | 
 **groups_request_schema** | [**GroupsRequestSchema**](GroupsRequestSchema.md)|  | [optional] 

### Return type

[**GroupsResponseSchema**](GroupsResponseSchema.md)

### Authorization

[apiToken](../README.md#apiToken), [oauth2](../README.md#oauth2)

### HTTP request headers

 - **Content-Type**: application/json
 - **Accept**: application/json

### HTTP response details

| Status code | Description | Response headers |
|-------------|-------------|------------------|
**200** | Success |  -  |
**403** | Forbidden |  -  |
**404** | Not Found |  -  |
**429** | Too Many Requests |  -  |

[[Back to top]](#) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to Model list]](../README.md#documentation-for-models) [[Back to README]](../README.md)

# **create_identity_source_groups_memberships**
> create_identity_source_groups_memberships(identity_source_id, group_or_external_id, membership_request_schema=membership_request_schema)

Create the memberships for the given identity source group

Creates the group memberships for the given identity source group

### Example

* Api Key Authentication (apiToken):
* OAuth Authentication (oauth2):

```python
import okta
from okta.models.membership_request_schema import MembershipRequestSchema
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
    api_instance = okta.IdentitySourceApi(api_client)
    identity_source_id = '0oa3l6l6WK6h0R0QW0g4' # str | The ID of the identity source for which the session is created
    group_or_external_id = '00gsl4xM9ys8TdnbZ0g4 or GROUPEXT123456784C2IF' # str | The Okta group ID or external ID of the identity source group
    membership_request_schema = okta.MembershipRequestSchema() # MembershipRequestSchema |  (optional)

    try:
        # Create the memberships for the given identity source group
        api_instance.create_identity_source_groups_memberships(identity_source_id, group_or_external_id, membership_request_schema=membership_request_schema)
    except Exception as e:
        print("Exception when calling IdentitySourceApi->create_identity_source_groups_memberships: %s\n" % e)
```



### Parameters


Name | Type | Description  | Notes
------------- | ------------- | ------------- | -------------
 **identity_source_id** | **str**| The ID of the identity source for which the session is created | 
 **group_or_external_id** | **str**| The Okta group ID or external ID of the identity source group | 
 **membership_request_schema** | [**MembershipRequestSchema**](MembershipRequestSchema.md)|  | [optional] 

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
**404** | Not Found |  -  |
**429** | Too Many Requests |  -  |

[[Back to top]](#) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to Model list]](../README.md#documentation-for-models) [[Back to README]](../README.md)

# **create_identity_source_user**
> create_identity_source_user(identity_source_id, user_request_schema=user_request_schema)

Create an identity source user

Creates a user in an identity source for the given identity source instance

### Example

* Api Key Authentication (apiToken):
* OAuth Authentication (oauth2):

```python
import okta
from okta.models.user_request_schema import UserRequestSchema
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
    api_instance = okta.IdentitySourceApi(api_client)
    identity_source_id = '0oa3l6l6WK6h0R0QW0g4' # str | The ID of the identity source for which the session is created
    user_request_schema = okta.UserRequestSchema() # UserRequestSchema |  (optional)

    try:
        # Create an identity source user
        api_instance.create_identity_source_user(identity_source_id, user_request_schema=user_request_schema)
    except Exception as e:
        print("Exception when calling IdentitySourceApi->create_identity_source_user: %s\n" % e)
```



### Parameters


Name | Type | Description  | Notes
------------- | ------------- | ------------- | -------------
 **identity_source_id** | **str**| The ID of the identity source for which the session is created | 
 **user_request_schema** | [**UserRequestSchema**](UserRequestSchema.md)|  | [optional] 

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
**200** | Success |  -  |
**403** | Forbidden |  -  |
**404** | Not Found |  -  |
**429** | Too Many Requests |  -  |

[[Back to top]](#) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to Model list]](../README.md#documentation-for-models) [[Back to README]](../README.md)

# **delete_identity_source_group**
> delete_identity_source_group(identity_source_id, group_or_external_id)

Delete an identity source group

Deletes a group in an identity source for a given identity source ID and group ID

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
    api_instance = okta.IdentitySourceApi(api_client)
    identity_source_id = '0oa3l6l6WK6h0R0QW0g4' # str | The ID of the identity source for which the session is created
    group_or_external_id = '00gsl4xM9ys8TdnbZ0g4 or GROUPEXT123456784C2IF' # str | The Okta group ID or external ID of the identity source group

    try:
        # Delete an identity source group
        api_instance.delete_identity_source_group(identity_source_id, group_or_external_id)
    except Exception as e:
        print("Exception when calling IdentitySourceApi->delete_identity_source_group: %s\n" % e)
```



### Parameters


Name | Type | Description  | Notes
------------- | ------------- | ------------- | -------------
 **identity_source_id** | **str**| The ID of the identity source for which the session is created | 
 **group_or_external_id** | **str**| The Okta group ID or external ID of the identity source group | 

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
**429** | Too Many Requests |  -  |

[[Back to top]](#) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to Model list]](../README.md#documentation-for-models) [[Back to README]](../README.md)

# **delete_identity_source_group_memberships**
> delete_identity_source_group_memberships(identity_source_id, group_or_external_id, member_external_id)

Delete the memberships for the specified identity source group

Deletes group memberships for the specified identity source group using member external IDs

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
    api_instance = okta.IdentitySourceApi(api_client)
    identity_source_id = '0oa3l6l6WK6h0R0QW0g4' # str | The ID of the identity source for which the session is created
    group_or_external_id = '00gsl4xM9ys8TdnbZ0g4 or GROUPEXT123456784C2IF' # str | The Okta group ID or external ID of the identity source group
    member_external_id = 'USEREXT123456784C2IFA' # str | The external ID of the identity source user

    try:
        # Delete the memberships for the specified identity source group
        api_instance.delete_identity_source_group_memberships(identity_source_id, group_or_external_id, member_external_id)
    except Exception as e:
        print("Exception when calling IdentitySourceApi->delete_identity_source_group_memberships: %s\n" % e)
```



### Parameters


Name | Type | Description  | Notes
------------- | ------------- | ------------- | -------------
 **identity_source_id** | **str**| The ID of the identity source for which the session is created | 
 **group_or_external_id** | **str**| The Okta group ID or external ID of the identity source group | 
 **member_external_id** | **str**| The external ID of the identity source user | 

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
**429** | Too Many Requests |  -  |

[[Back to top]](#) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to Model list]](../README.md#documentation-for-models) [[Back to README]](../README.md)

# **delete_identity_source_user**
> delete_identity_source_user(identity_source_id, external_id)

Delete an identity source user

Deletes a user in an identity source for the given identity source instance and external ID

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
    api_instance = okta.IdentitySourceApi(api_client)
    identity_source_id = '0oa3l6l6WK6h0R0QW0g4' # str | The ID of the identity source for which the session is created
    external_id = '00u7m9p9ZT8k2S2EX1f7' # str | The external ID of the user

    try:
        # Delete an identity source user
        api_instance.delete_identity_source_user(identity_source_id, external_id)
    except Exception as e:
        print("Exception when calling IdentitySourceApi->delete_identity_source_user: %s\n" % e)
```



### Parameters


Name | Type | Description  | Notes
------------- | ------------- | ------------- | -------------
 **identity_source_id** | **str**| The ID of the identity source for which the session is created | 
 **external_id** | **str**| The external ID of the user | 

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
**429** | Too Many Requests |  -  |

[[Back to top]](#) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to Model list]](../README.md#documentation-for-models) [[Back to README]](../README.md)

# **get_identity_source_group**
> GroupsResponseSchema get_identity_source_group(identity_source_id, group_or_external_id)

Retrieve an identity source group

Retrieves a group from an identity source for a given identity source ID and group ID or external ID

### Example

* Api Key Authentication (apiToken):
* OAuth Authentication (oauth2):

```python
import okta
from okta.models.groups_response_schema import GroupsResponseSchema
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
    api_instance = okta.IdentitySourceApi(api_client)
    identity_source_id = '0oa3l6l6WK6h0R0QW0g4' # str | The ID of the identity source for which the session is created
    group_or_external_id = '00gsl4xM9ys8TdnbZ0g4 or GROUPEXT123456784C2IF' # str | The Okta group ID or external ID of the identity source group

    try:
        # Retrieve an identity source group
        api_response = api_instance.get_identity_source_group(identity_source_id, group_or_external_id)
        print("The response of IdentitySourceApi->get_identity_source_group:\n")
        pprint(api_response)
    except Exception as e:
        print("Exception when calling IdentitySourceApi->get_identity_source_group: %s\n" % e)
```



### Parameters


Name | Type | Description  | Notes
------------- | ------------- | ------------- | -------------
 **identity_source_id** | **str**| The ID of the identity source for which the session is created | 
 **group_or_external_id** | **str**| The Okta group ID or external ID of the identity source group | 

### Return type

[**GroupsResponseSchema**](GroupsResponseSchema.md)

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

# **get_identity_source_group_memberships**
> GroupMembershipsResponseSchema get_identity_source_group_memberships(identity_source_id, group_or_external_id, after=after, limit=limit)

Retrieve the memberships for the given identity source group

Retrieves the group memberships for the given identity source group in the given identity source instance

### Example

* Api Key Authentication (apiToken):
* OAuth Authentication (oauth2):

```python
import okta
from okta.models.group_memberships_response_schema import GroupMembershipsResponseSchema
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
    api_instance = okta.IdentitySourceApi(api_client)
    identity_source_id = '0oa3l6l6WK6h0R0QW0g4' # str | The ID of the identity source for which the session is created
    group_or_external_id = '00gsl4xM9ys8TdnbZ0g4 or GROUPEXT123456784C2IF' # str | The Okta group ID or external ID of the identity source group
    after = 'after_example' # str | The cursor to use for pagination. It is an opaque string that specifies your current location in the list and is obtained from the `Link` response header. See [Pagination](https://developer.okta.com/docs/api/#pagination) and [Link header](https://developer.okta.com/docs/api/#link-header). (optional)
    limit = 56 # int | Specifies the number of group membership results in a page. Okta recommends using a specific value other than the default or maximum. If your request times out, retry your request with a smaller `limit` and [page the results](https://developer.okta.com/docs/api/#pagination). (optional)

    try:
        # Retrieve the memberships for the given identity source group
        api_response = api_instance.get_identity_source_group_memberships(identity_source_id, group_or_external_id, after=after, limit=limit)
        print("The response of IdentitySourceApi->get_identity_source_group_memberships:\n")
        pprint(api_response)
    except Exception as e:
        print("Exception when calling IdentitySourceApi->get_identity_source_group_memberships: %s\n" % e)
```



### Parameters


Name | Type | Description  | Notes
------------- | ------------- | ------------- | -------------
 **identity_source_id** | **str**| The ID of the identity source for which the session is created | 
 **group_or_external_id** | **str**| The Okta group ID or external ID of the identity source group | 
 **after** | **str**| The cursor to use for pagination. It is an opaque string that specifies your current location in the list and is obtained from the &#x60;Link&#x60; response header. See [Pagination](https://developer.okta.com/docs/api/#pagination) and [Link header](https://developer.okta.com/docs/api/#link-header). | [optional] 
 **limit** | **int**| Specifies the number of group membership results in a page. Okta recommends using a specific value other than the default or maximum. If your request times out, retry your request with a smaller &#x60;limit&#x60; and [page the results](https://developer.okta.com/docs/api/#pagination). | [optional] 

### Return type

[**GroupMembershipsResponseSchema**](GroupMembershipsResponseSchema.md)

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

# **get_identity_source_user**
> UserResponseSchema get_identity_source_user(identity_source_id, external_id)

Retrieve an identity source user

Retrieves a user by external ID in an identity source for the given identity source instance

### Example

* Api Key Authentication (apiToken):
* OAuth Authentication (oauth2):

```python
import okta
from okta.models.user_response_schema import UserResponseSchema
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
    api_instance = okta.IdentitySourceApi(api_client)
    identity_source_id = '0oa3l6l6WK6h0R0QW0g4' # str | The ID of the identity source for which the session is created
    external_id = '00u7m9p9ZT8k2S2EX1f7' # str | The external ID of the user

    try:
        # Retrieve an identity source user
        api_response = api_instance.get_identity_source_user(identity_source_id, external_id)
        print("The response of IdentitySourceApi->get_identity_source_user:\n")
        pprint(api_response)
    except Exception as e:
        print("Exception when calling IdentitySourceApi->get_identity_source_user: %s\n" % e)
```



### Parameters


Name | Type | Description  | Notes
------------- | ------------- | ------------- | -------------
 **identity_source_id** | **str**| The ID of the identity source for which the session is created | 
 **external_id** | **str**| The external ID of the user | 

### Return type

[**UserResponseSchema**](UserResponseSchema.md)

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

# **replace_existing_identity_source_user**
> UserResponseSchema replace_existing_identity_source_user(identity_source_id, external_id, user_request_schema=user_request_schema)

Replace an existing identity source user

Replaces an existing user for the given identity source instance and external ID

### Example

* Api Key Authentication (apiToken):
* OAuth Authentication (oauth2):

```python
import okta
from okta.models.user_request_schema import UserRequestSchema
from okta.models.user_response_schema import UserResponseSchema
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
    api_instance = okta.IdentitySourceApi(api_client)
    identity_source_id = '0oa3l6l6WK6h0R0QW0g4' # str | The ID of the identity source for which the session is created
    external_id = '00u7m9p9ZT8k2S2EX1f7' # str | The external ID of the user
    user_request_schema = okta.UserRequestSchema() # UserRequestSchema |  (optional)

    try:
        # Replace an existing identity source user
        api_response = api_instance.replace_existing_identity_source_user(identity_source_id, external_id, user_request_schema=user_request_schema)
        print("The response of IdentitySourceApi->replace_existing_identity_source_user:\n")
        pprint(api_response)
    except Exception as e:
        print("Exception when calling IdentitySourceApi->replace_existing_identity_source_user: %s\n" % e)
```



### Parameters


Name | Type | Description  | Notes
------------- | ------------- | ------------- | -------------
 **identity_source_id** | **str**| The ID of the identity source for which the session is created | 
 **external_id** | **str**| The external ID of the user | 
 **user_request_schema** | [**UserRequestSchema**](UserRequestSchema.md)|  | [optional] 

### Return type

[**UserResponseSchema**](UserResponseSchema.md)

### Authorization

[apiToken](../README.md#apiToken), [oauth2](../README.md#oauth2)

### HTTP request headers

 - **Content-Type**: application/json
 - **Accept**: application/json

### HTTP response details

| Status code | Description | Response headers |
|-------------|-------------|------------------|
**200** | Success |  -  |
**403** | Forbidden |  -  |
**404** | Not Found |  -  |
**429** | Too Many Requests |  -  |

[[Back to top]](#) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to Model list]](../README.md#documentation-for-models) [[Back to README]](../README.md)

# **update_identity_source_groups**
> GroupsResponseSchema update_identity_source_groups(identity_source_id, group_or_external_id, groups_request_schema=groups_request_schema)

Update an identity source group

Updates a group to an identity source for the given identity source instance and group ID

### Example

* Api Key Authentication (apiToken):
* OAuth Authentication (oauth2):

```python
import okta
from okta.models.groups_request_schema import GroupsRequestSchema
from okta.models.groups_response_schema import GroupsResponseSchema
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
    api_instance = okta.IdentitySourceApi(api_client)
    identity_source_id = '0oa3l6l6WK6h0R0QW0g4' # str | The ID of the identity source for which the session is created
    group_or_external_id = '00gsl4xM9ys8TdnbZ0g4 or GROUPEXT123456784C2IF' # str | The Okta group ID or external ID of the identity source group
    groups_request_schema = okta.GroupsRequestSchema() # GroupsRequestSchema |  (optional)

    try:
        # Update an identity source group
        api_response = api_instance.update_identity_source_groups(identity_source_id, group_or_external_id, groups_request_schema=groups_request_schema)
        print("The response of IdentitySourceApi->update_identity_source_groups:\n")
        pprint(api_response)
    except Exception as e:
        print("Exception when calling IdentitySourceApi->update_identity_source_groups: %s\n" % e)
```



### Parameters


Name | Type | Description  | Notes
------------- | ------------- | ------------- | -------------
 **identity_source_id** | **str**| The ID of the identity source for which the session is created | 
 **group_or_external_id** | **str**| The Okta group ID or external ID of the identity source group | 
 **groups_request_schema** | [**GroupsRequestSchema**](GroupsRequestSchema.md)|  | [optional] 

### Return type

[**GroupsResponseSchema**](GroupsResponseSchema.md)

### Authorization

[apiToken](../README.md#apiToken), [oauth2](../README.md#oauth2)

### HTTP request headers

 - **Content-Type**: application/json
 - **Accept**: application/json

### HTTP response details

| Status code | Description | Response headers |
|-------------|-------------|------------------|
**200** | Success |  -  |
**403** | Forbidden |  -  |
**404** | Not Found |  -  |
**429** | Too Many Requests |  -  |

[[Back to top]](#) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to Model list]](../README.md#documentation-for-models) [[Back to README]](../README.md)

# **update_identity_source_users**
> UserResponseSchema update_identity_source_users(identity_source_id, external_id, users_update_request_schema=users_update_request_schema)

Update an identity source user

Updates a user to an identity source for the given identity source instance and external ID

### Example

* Api Key Authentication (apiToken):
* OAuth Authentication (oauth2):

```python
import okta
from okta.models.user_response_schema import UserResponseSchema
from okta.models.users_update_request_schema import UsersUpdateRequestSchema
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
    api_instance = okta.IdentitySourceApi(api_client)
    identity_source_id = '0oa3l6l6WK6h0R0QW0g4' # str | The ID of the identity source for which the session is created
    external_id = '00u7m9p9ZT8k2S2EX1f7' # str | The external ID of the user
    users_update_request_schema = okta.UsersUpdateRequestSchema() # UsersUpdateRequestSchema |  (optional)

    try:
        # Update an identity source user
        api_response = api_instance.update_identity_source_users(identity_source_id, external_id, users_update_request_schema=users_update_request_schema)
        print("The response of IdentitySourceApi->update_identity_source_users:\n")
        pprint(api_response)
    except Exception as e:
        print("Exception when calling IdentitySourceApi->update_identity_source_users: %s\n" % e)
```



### Parameters


Name | Type | Description  | Notes
------------- | ------------- | ------------- | -------------
 **identity_source_id** | **str**| The ID of the identity source for which the session is created | 
 **external_id** | **str**| The external ID of the user | 
 **users_update_request_schema** | [**UsersUpdateRequestSchema**](UsersUpdateRequestSchema.md)|  | [optional] 

### Return type

[**UserResponseSchema**](UserResponseSchema.md)

### Authorization

[apiToken](../README.md#apiToken), [oauth2](../README.md#oauth2)

### HTTP request headers

 - **Content-Type**: application/json
 - **Accept**: application/json

### HTTP response details

| Status code | Description | Response headers |
|-------------|-------------|------------------|
**200** | Success |  -  |
**403** | Forbidden |  -  |
**404** | Not Found |  -  |
**429** | Too Many Requests |  -  |

[[Back to top]](#) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to Model list]](../README.md#documentation-for-models) [[Back to README]](../README.md)

# **upload_identity_source_data_for_delete**
> upload_identity_source_data_for_delete(identity_source_id, session_id, bulk_delete_request_body=bulk_delete_request_body)

Upload the data to be deleted in Okta

Uploads external IDs of entities that need to be deleted in Okta from the identity source for the given session

### Example

* Api Key Authentication (apiToken):
* OAuth Authentication (oauth2):

```python
import okta
from okta.models.bulk_delete_request_body import BulkDeleteRequestBody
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
    api_instance = okta.IdentitySourceApi(api_client)
    identity_source_id = '0oa3l6l6WK6h0R0QW0g4' # str | The ID of the identity source for which the session is created
    session_id = 'aps1qqonvr2SZv6o70h8' # str | The ID of the identity source session
    bulk_delete_request_body = okta.BulkDeleteRequestBody() # BulkDeleteRequestBody |  (optional)

    try:
        # Upload the data to be deleted in Okta
        api_instance.upload_identity_source_data_for_delete(identity_source_id, session_id, bulk_delete_request_body=bulk_delete_request_body)
    except Exception as e:
        print("Exception when calling IdentitySourceApi->upload_identity_source_data_for_delete: %s\n" % e)
```



### Parameters


Name | Type | Description  | Notes
------------- | ------------- | ------------- | -------------
 **identity_source_id** | **str**| The ID of the identity source for which the session is created | 
 **session_id** | **str**| The ID of the identity source session | 
 **bulk_delete_request_body** | [**BulkDeleteRequestBody**](BulkDeleteRequestBody.md)|  | [optional] 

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
**202** | Accepted |  -  |
**400** | Bad Request |  -  |
**403** | Forbidden |  -  |
**404** | Not Found |  -  |
**429** | Too Many Requests |  -  |

[[Back to top]](#) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to Model list]](../README.md#documentation-for-models) [[Back to README]](../README.md)

# **upload_identity_source_data_for_upsert**
> upload_identity_source_data_for_upsert(identity_source_id, session_id, bulk_upsert_request_body=bulk_upsert_request_body)

Upload the data to be upserted in Okta

Uploads entities that need to be inserted or updated in Okta from the identity source for the given session

### Example

* Api Key Authentication (apiToken):
* OAuth Authentication (oauth2):

```python
import okta
from okta.models.bulk_upsert_request_body import BulkUpsertRequestBody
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
    api_instance = okta.IdentitySourceApi(api_client)
    identity_source_id = '0oa3l6l6WK6h0R0QW0g4' # str | The ID of the identity source for which the session is created
    session_id = 'aps1qqonvr2SZv6o70h8' # str | The ID of the identity source session
    bulk_upsert_request_body = okta.BulkUpsertRequestBody() # BulkUpsertRequestBody |  (optional)

    try:
        # Upload the data to be upserted in Okta
        api_instance.upload_identity_source_data_for_upsert(identity_source_id, session_id, bulk_upsert_request_body=bulk_upsert_request_body)
    except Exception as e:
        print("Exception when calling IdentitySourceApi->upload_identity_source_data_for_upsert: %s\n" % e)
```



### Parameters


Name | Type | Description  | Notes
------------- | ------------- | ------------- | -------------
 **identity_source_id** | **str**| The ID of the identity source for which the session is created | 
 **session_id** | **str**| The ID of the identity source session | 
 **bulk_upsert_request_body** | [**BulkUpsertRequestBody**](BulkUpsertRequestBody.md)|  | [optional] 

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
**202** | Accepted |  -  |
**400** | Bad Request |  -  |
**403** | Forbidden |  -  |
**404** | Not Found |  -  |
**429** | Too Many Requests |  -  |

[[Back to top]](#) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to Model list]](../README.md#documentation-for-models) [[Back to README]](../README.md)

# **upload_identity_source_devices_for_delete**
> upload_identity_source_devices_for_delete(identity_source_id, session_id, bulk_device_delete_request_body=bulk_device_delete_request_body)

Upload the device external IDs to be deleted in Okta

Uploads external IDs of devices that need to be deleted in Okta from the identity source for the given session

### Example

* Api Key Authentication (apiToken):
* OAuth Authentication (oauth2):

```python
import okta
from okta.models.bulk_device_delete_request_body import BulkDeviceDeleteRequestBody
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
    api_instance = okta.IdentitySourceApi(api_client)
    identity_source_id = '0oa3l6l6WK6h0R0QW0g4' # str | The ID of the identity source for which the session is created
    session_id = 'aps1qqonvr2SZv6o70h8' # str | The ID of the identity source session
    bulk_device_delete_request_body = okta.BulkDeviceDeleteRequestBody() # BulkDeviceDeleteRequestBody |  (optional)

    try:
        # Upload the device external IDs to be deleted in Okta
        api_instance.upload_identity_source_devices_for_delete(identity_source_id, session_id, bulk_device_delete_request_body=bulk_device_delete_request_body)
    except Exception as e:
        print("Exception when calling IdentitySourceApi->upload_identity_source_devices_for_delete: %s\n" % e)
```



### Parameters


Name | Type | Description  | Notes
------------- | ------------- | ------------- | -------------
 **identity_source_id** | **str**| The ID of the identity source for which the session is created | 
 **session_id** | **str**| The ID of the identity source session | 
 **bulk_device_delete_request_body** | [**BulkDeviceDeleteRequestBody**](BulkDeviceDeleteRequestBody.md)|  | [optional] 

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
**202** | Accepted |  -  |
**400** | Bad Request |  -  |
**403** | Forbidden |  -  |
**404** | Not Found |  -  |
**429** | Too Many Requests |  -  |

[[Back to top]](#) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to Model list]](../README.md#documentation-for-models) [[Back to README]](../README.md)

# **upload_identity_source_devices_for_upsert**
> upload_identity_source_devices_for_upsert(identity_source_id, session_id, bulk_device_upsert_request_body=bulk_device_upsert_request_body)

Upload the device profiles to be upserted in Okta

Uploads device profiles that need to be inserted or updated in Okta from the identity source for the given session

### Example

* Api Key Authentication (apiToken):
* OAuth Authentication (oauth2):

```python
import okta
from okta.models.bulk_device_upsert_request_body import BulkDeviceUpsertRequestBody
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
    api_instance = okta.IdentitySourceApi(api_client)
    identity_source_id = '0oa3l6l6WK6h0R0QW0g4' # str | The ID of the identity source for which the session is created
    session_id = 'aps1qqonvr2SZv6o70h8' # str | The ID of the identity source session
    bulk_device_upsert_request_body = okta.BulkDeviceUpsertRequestBody() # BulkDeviceUpsertRequestBody |  (optional)

    try:
        # Upload the device profiles to be upserted in Okta
        api_instance.upload_identity_source_devices_for_upsert(identity_source_id, session_id, bulk_device_upsert_request_body=bulk_device_upsert_request_body)
    except Exception as e:
        print("Exception when calling IdentitySourceApi->upload_identity_source_devices_for_upsert: %s\n" % e)
```



### Parameters


Name | Type | Description  | Notes
------------- | ------------- | ------------- | -------------
 **identity_source_id** | **str**| The ID of the identity source for which the session is created | 
 **session_id** | **str**| The ID of the identity source session | 
 **bulk_device_upsert_request_body** | [**BulkDeviceUpsertRequestBody**](BulkDeviceUpsertRequestBody.md)|  | [optional] 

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
**202** | Accepted |  -  |
**400** | Bad Request |  -  |
**403** | Forbidden |  -  |
**404** | Not Found |  -  |
**429** | Too Many Requests |  -  |

[[Back to top]](#) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to Model list]](../README.md#documentation-for-models) [[Back to README]](../README.md)

# **upload_identity_source_group_memberships_for_delete**
> upload_identity_source_group_memberships_for_delete(identity_source_id, session_id, bulk_group_memberships_delete_request_body=bulk_group_memberships_delete_request_body)

Upload the group memberships to be deleted in Okta

Uploads the group memberships that need to be deleted in Okta from the identity source for the given session

### Example

* Api Key Authentication (apiToken):
* OAuth Authentication (oauth2):

```python
import okta
from okta.models.bulk_group_memberships_delete_request_body import BulkGroupMembershipsDeleteRequestBody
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
    api_instance = okta.IdentitySourceApi(api_client)
    identity_source_id = '0oa3l6l6WK6h0R0QW0g4' # str | The ID of the identity source for which the session is created
    session_id = 'aps1qqonvr2SZv6o70h8' # str | The ID of the identity source session
    bulk_group_memberships_delete_request_body = okta.BulkGroupMembershipsDeleteRequestBody() # BulkGroupMembershipsDeleteRequestBody |  (optional)

    try:
        # Upload the group memberships to be deleted in Okta
        api_instance.upload_identity_source_group_memberships_for_delete(identity_source_id, session_id, bulk_group_memberships_delete_request_body=bulk_group_memberships_delete_request_body)
    except Exception as e:
        print("Exception when calling IdentitySourceApi->upload_identity_source_group_memberships_for_delete: %s\n" % e)
```



### Parameters


Name | Type | Description  | Notes
------------- | ------------- | ------------- | -------------
 **identity_source_id** | **str**| The ID of the identity source for which the session is created | 
 **session_id** | **str**| The ID of the identity source session | 
 **bulk_group_memberships_delete_request_body** | [**BulkGroupMembershipsDeleteRequestBody**](BulkGroupMembershipsDeleteRequestBody.md)|  | [optional] 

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
**202** | Accepted |  -  |
**400** | Bad Request |  -  |
**403** | Forbidden |  -  |
**404** | Not Found |  -  |
**429** | Too Many Requests |  -  |

[[Back to top]](#) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to Model list]](../README.md#documentation-for-models) [[Back to README]](../README.md)

# **upload_identity_source_group_memberships_for_upsert**
> upload_identity_source_group_memberships_for_upsert(identity_source_id, session_id, bulk_group_memberships_upsert_request_body=bulk_group_memberships_upsert_request_body)

Upload the group memberships to be upserted in Okta

Uploads the group memberships that need to be inserted or updated in Okta from the identity source for the given session

### Example

* Api Key Authentication (apiToken):
* OAuth Authentication (oauth2):

```python
import okta
from okta.models.bulk_group_memberships_upsert_request_body import BulkGroupMembershipsUpsertRequestBody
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
    api_instance = okta.IdentitySourceApi(api_client)
    identity_source_id = '0oa3l6l6WK6h0R0QW0g4' # str | The ID of the identity source for which the session is created
    session_id = 'aps1qqonvr2SZv6o70h8' # str | The ID of the identity source session
    bulk_group_memberships_upsert_request_body = okta.BulkGroupMembershipsUpsertRequestBody() # BulkGroupMembershipsUpsertRequestBody |  (optional)

    try:
        # Upload the group memberships to be upserted in Okta
        api_instance.upload_identity_source_group_memberships_for_upsert(identity_source_id, session_id, bulk_group_memberships_upsert_request_body=bulk_group_memberships_upsert_request_body)
    except Exception as e:
        print("Exception when calling IdentitySourceApi->upload_identity_source_group_memberships_for_upsert: %s\n" % e)
```



### Parameters


Name | Type | Description  | Notes
------------- | ------------- | ------------- | -------------
 **identity_source_id** | **str**| The ID of the identity source for which the session is created | 
 **session_id** | **str**| The ID of the identity source session | 
 **bulk_group_memberships_upsert_request_body** | [**BulkGroupMembershipsUpsertRequestBody**](BulkGroupMembershipsUpsertRequestBody.md)|  | [optional] 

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
**202** | Accepted |  -  |
**400** | Bad Request |  -  |
**403** | Forbidden |  -  |
**404** | Not Found |  -  |
**429** | Too Many Requests |  -  |

[[Back to top]](#) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to Model list]](../README.md#documentation-for-models) [[Back to README]](../README.md)

# **upload_identity_source_groups_data_for_delete**
> upload_identity_source_groups_data_for_delete(identity_source_id, session_id, bulk_group_delete_request_body=bulk_group_delete_request_body)

Upload the group external IDs to be deleted in Okta

Uploads external IDs of groups that need to be deleted in Okta from the identity source for the given session

### Example

* Api Key Authentication (apiToken):
* OAuth Authentication (oauth2):

```python
import okta
from okta.models.bulk_group_delete_request_body import BulkGroupDeleteRequestBody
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
    api_instance = okta.IdentitySourceApi(api_client)
    identity_source_id = '0oa3l6l6WK6h0R0QW0g4' # str | The ID of the identity source for which the session is created
    session_id = 'aps1qqonvr2SZv6o70h8' # str | The ID of the identity source session
    bulk_group_delete_request_body = okta.BulkGroupDeleteRequestBody() # BulkGroupDeleteRequestBody |  (optional)

    try:
        # Upload the group external IDs to be deleted in Okta
        api_instance.upload_identity_source_groups_data_for_delete(identity_source_id, session_id, bulk_group_delete_request_body=bulk_group_delete_request_body)
    except Exception as e:
        print("Exception when calling IdentitySourceApi->upload_identity_source_groups_data_for_delete: %s\n" % e)
```



### Parameters


Name | Type | Description  | Notes
------------- | ------------- | ------------- | -------------
 **identity_source_id** | **str**| The ID of the identity source for which the session is created | 
 **session_id** | **str**| The ID of the identity source session | 
 **bulk_group_delete_request_body** | [**BulkGroupDeleteRequestBody**](BulkGroupDeleteRequestBody.md)|  | [optional] 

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
**202** | Accepted |  -  |
**400** | Bad Request |  -  |
**403** | Forbidden |  -  |
**404** | Not Found |  -  |
**429** | Too Many Requests |  -  |

[[Back to top]](#) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to Model list]](../README.md#documentation-for-models) [[Back to README]](../README.md)

# **upload_identity_source_groups_for_upsert**
> upload_identity_source_groups_for_upsert(identity_source_id, session_id, bulk_group_upsert_request_body=bulk_group_upsert_request_body)

Upload the group profiles without memberships to be upserted in Okta

Uploads the group profiles without memberships that need to be inserted or updated in Okta from the identity source for the given session

### Example

* Api Key Authentication (apiToken):
* OAuth Authentication (oauth2):

```python
import okta
from okta.models.bulk_group_upsert_request_body import BulkGroupUpsertRequestBody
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
    api_instance = okta.IdentitySourceApi(api_client)
    identity_source_id = '0oa3l6l6WK6h0R0QW0g4' # str | The ID of the identity source for which the session is created
    session_id = 'aps1qqonvr2SZv6o70h8' # str | The ID of the identity source session
    bulk_group_upsert_request_body = okta.BulkGroupUpsertRequestBody() # BulkGroupUpsertRequestBody |  (optional)

    try:
        # Upload the group profiles without memberships to be upserted in Okta
        api_instance.upload_identity_source_groups_for_upsert(identity_source_id, session_id, bulk_group_upsert_request_body=bulk_group_upsert_request_body)
    except Exception as e:
        print("Exception when calling IdentitySourceApi->upload_identity_source_groups_for_upsert: %s\n" % e)
```



### Parameters


Name | Type | Description  | Notes
------------- | ------------- | ------------- | -------------
 **identity_source_id** | **str**| The ID of the identity source for which the session is created | 
 **session_id** | **str**| The ID of the identity source session | 
 **bulk_group_upsert_request_body** | [**BulkGroupUpsertRequestBody**](BulkGroupUpsertRequestBody.md)|  | [optional] 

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
**202** | Accepted |  -  |
**400** | Bad Request |  -  |
**403** | Forbidden |  -  |
**404** | Not Found |  -  |
**429** | Too Many Requests |  -  |

[[Back to top]](#) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to Model list]](../README.md#documentation-for-models) [[Back to README]](../README.md)

