# okta.ApplicationApi

All URIs are relative to *https://subdomain.okta.com*

Method | HTTP request | Description
------------- | ------------- | -------------
[**activate_application**](ApplicationApi.md#activate_application) | **POST** /api/v1/apps/{appId}/lifecycle/activate | Activate an application
[**create_application**](ApplicationApi.md#create_application) | **POST** /api/v1/apps | Create an application
[**deactivate_application**](ApplicationApi.md#deactivate_application) | **POST** /api/v1/apps/{appId}/lifecycle/deactivate | Deactivate an application
[**delete_application**](ApplicationApi.md#delete_application) | **DELETE** /api/v1/apps/{appId} | Delete an application
[**get_application**](ApplicationApi.md#get_application) | **GET** /api/v1/apps/{appId} | Retrieve an application
[**get_applications_csv_export**](ApplicationApi.md#get_applications_csv_export) | **GET** /api/v1/apps/export | Retrieve a CSV export of filtered applications
[**list_app_type_usage**](ApplicationApi.md#list_app_type_usage) | **GET** /api/v1/apps/types | List all app types with instance counts
[**list_applications**](ApplicationApi.md#list_applications) | **GET** /api/v1/apps | List all applications
[**list_applications_by_search**](ApplicationApi.md#list_applications_by_search) | **GET** /api/v1/apps/search | List all applications that match search filters
[**replace_application**](ApplicationApi.md#replace_application) | **PUT** /api/v1/apps/{appId} | Replace an application


# **activate_application**
> Success activate_application(app_id)

Activate an application

Activates an inactive application

### Example

* Api Key Authentication (apiToken):
* OAuth Authentication (oauth2):

```python
import okta
from okta.models.success import Success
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
    api_instance = okta.ApplicationApi(api_client)
    app_id = '0oafxqCAJWWGELFTYASJ' # str | Application ID

    try:
        # Activate an application
        api_response = api_instance.activate_application(app_id)
        print("The response of ApplicationApi->activate_application:\n")
        pprint(api_response)
    except Exception as e:
        print("Exception when calling ApplicationApi->activate_application: %s\n" % e)
```



### Parameters


Name | Type | Description  | Notes
------------- | ------------- | ------------- | -------------
 **app_id** | **str**| Application ID | 

### Return type

[**Success**](Success.md)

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

# **create_application**
> Application create_application(application, activate=activate, okta_access_gateway_agent=okta_access_gateway_agent)

Create an application

Creates an app instance in your Okta org.  You can either create an OIN app instance or a custom app instance: * OIN app instances have prescribed `name` (key app definition) and `signOnMode` options. See the [OIN schemas](/openapi/okta-management/management/tags/application) for the request body. * For custom app instances, select the [signOnMode](/openapi/okta-management/management/tags/application/other/createapplication#application/createapplication/t=request&path=&d=0/signonmode) that pertains to your app and specify the required parameters in the request body. 

### Example

* Api Key Authentication (apiToken):
* OAuth Authentication (oauth2):

```python
import okta
from okta.models.application import Application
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
    api_instance = okta.ApplicationApi(api_client)
    application = okta.Application() # Application | 
    activate = True # bool | Executes activation lifecycle operation when creating the app (optional) (default to True)
    okta_access_gateway_agent = 'okta_access_gateway_agent_example' # str |  (optional)

    try:
        # Create an application
        api_response = api_instance.create_application(application, activate=activate, okta_access_gateway_agent=okta_access_gateway_agent)
        print("The response of ApplicationApi->create_application:\n")
        pprint(api_response)
    except Exception as e:
        print("Exception when calling ApplicationApi->create_application: %s\n" % e)
```



### Parameters


Name | Type | Description  | Notes
------------- | ------------- | ------------- | -------------
 **application** | [**Application**](Application.md)|  | 
 **activate** | **bool**| Executes activation lifecycle operation when creating the app | [optional] [default to True]
 **okta_access_gateway_agent** | **str**|  | [optional] 

### Return type

[**Application**](Application.md)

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
**429** | Too Many Requests |  -  |

[[Back to top]](#) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to Model list]](../README.md#documentation-for-models) [[Back to README]](../README.md)

# **deactivate_application**
> Success deactivate_application(app_id)

Deactivate an application

Deactivates an active application  > **Note:** Deactivating an app triggers a full reconciliation of all users assigned to the app by groups. This reconcile process removes the app assignment for the deactivated app, and might also correct assignments that were supposed to be removed but failed previously.

### Example

* Api Key Authentication (apiToken):
* OAuth Authentication (oauth2):

```python
import okta
from okta.models.success import Success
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
    api_instance = okta.ApplicationApi(api_client)
    app_id = '0oafxqCAJWWGELFTYASJ' # str | Application ID

    try:
        # Deactivate an application
        api_response = api_instance.deactivate_application(app_id)
        print("The response of ApplicationApi->deactivate_application:\n")
        pprint(api_response)
    except Exception as e:
        print("Exception when calling ApplicationApi->deactivate_application: %s\n" % e)
```



### Parameters


Name | Type | Description  | Notes
------------- | ------------- | ------------- | -------------
 **app_id** | **str**| Application ID | 

### Return type

[**Success**](Success.md)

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

# **delete_application**
> delete_application(app_id)

Delete an application

Deletes an inactive application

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
    api_instance = okta.ApplicationApi(api_client)
    app_id = '0oafxqCAJWWGELFTYASJ' # str | Application ID

    try:
        # Delete an application
        api_instance.delete_application(app_id)
    except Exception as e:
        print("Exception when calling ApplicationApi->delete_application: %s\n" % e)
```



### Parameters


Name | Type | Description  | Notes
------------- | ------------- | ------------- | -------------
 **app_id** | **str**| Application ID | 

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

# **get_application**
> Application get_application(app_id, expand=expand)

Retrieve an application

Retrieves an application from your Okta organization by `id`

### Example

* Api Key Authentication (apiToken):
* OAuth Authentication (oauth2):

```python
import okta
from okta.models.application import Application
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
    api_instance = okta.ApplicationApi(api_client)
    app_id = '0oafxqCAJWWGELFTYASJ' # str | Application ID
    expand = 'user/0oa1gjh63g214q0Hq0g4' # str | An optional query parameter to return the specified [Application User](/openapi/okta-management/management/tags/applicationusers) in the `_embedded` property. Valid value: `expand=user/{userId}` (optional)

    try:
        # Retrieve an application
        api_response = api_instance.get_application(app_id, expand=expand)
        print("The response of ApplicationApi->get_application:\n")
        pprint(api_response)
    except Exception as e:
        print("Exception when calling ApplicationApi->get_application: %s\n" % e)
```



### Parameters


Name | Type | Description  | Notes
------------- | ------------- | ------------- | -------------
 **app_id** | **str**| Application ID | 
 **expand** | **str**| An optional query parameter to return the specified [Application User](/openapi/okta-management/management/tags/applicationusers) in the &#x60;_embedded&#x60; property. Valid value: &#x60;expand&#x3D;user/{userId}&#x60; | [optional] 

### Return type

[**Application**](Application.md)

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

# **get_applications_csv_export**
> str get_applications_csv_export(q=q, status=status, types=types, labels=labels)

Retrieve a CSV export of filtered applications

Retrieves the filtered AppInstance list as text/csv streamed over Transfer-Encoding: chunked. Accepts the same typed filters as List all applications that match search filters. The CSV rows match the on-screen search result row-for-row.  > **Notes:** > * `labels` is an exclusive filter. You can't combine it with `q`, `status`, or `types`. A request that passes `labels` together with any other filter returns a `400 Bad Request` response. > * A request that passes `labels` requires the `okta.governance.labels.read` scope in addition to `okta.apps.read`. > * The `labels` parameter filters the exported apps, but the CSV response body doesn't include the IGA label. There's no `labels` column in the export.

### Example

* Api Key Authentication (apiToken):
* OAuth Authentication (oauth2):

```python
import okta
from okta.models.app_instance_search_types import AppInstanceSearchTypes
from okta.models.app_instance_status import AppInstanceStatus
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
    api_instance = okta.ApplicationApi(api_client)
    q = 'salesforce' # str | Case-insensitive substring match on app display name and instance label. Minimum 1 character; leading/trailing whitespace is trimmed.  (optional)
    status = [okta.AppInstanceStatus()] # List[AppInstanceStatus] | A comma-separated list of app statuses. Multiple values are combined using OR logic. Example: `status=ACTIVE,INACTIVE`.  (optional)
    types = [okta.AppInstanceSearchTypes()] # List[AppInstanceSearchTypes] | A comma-separated list of app types. Multiple values are combined using OR logic within the fixed type taxonomy. Example: `types=SAML,OIDC,UNIVERSAL_LOGOUT`.  (optional)
    labels = ['[\"lbco3v6xlwdtEX2il1d6\",\"lbco3v6xlwdtEX2il1d7\"]'] # List[str] | A comma-separated list of Okta Identity Governance (IGA) label IDs assigned to the app instance. Each value is a 20-character IGA label ID (for example, `lbco3v6xlwdtEX2il1d6`), not a label display name. Multiple values are combined using OR logic.  > **Notes:** > * `labels` is an exclusive filter. You can't combine it with `q`, `status`, or `types`. A request that passes `labels` together with any other filter returns a `400 Bad Request` response. > * A request that passes `labels` requires the `okta.governance.labels.read` scope in addition to `okta.apps.read`.  (optional)

    try:
        # Retrieve a CSV export of filtered applications
        api_response = api_instance.get_applications_csv_export(q=q, status=status, types=types, labels=labels)
        print("The response of ApplicationApi->get_applications_csv_export:\n")
        pprint(api_response)
    except Exception as e:
        print("Exception when calling ApplicationApi->get_applications_csv_export: %s\n" % e)
```



### Parameters


Name | Type | Description  | Notes
------------- | ------------- | ------------- | -------------
 **q** | **str**| Case-insensitive substring match on app display name and instance label. Minimum 1 character; leading/trailing whitespace is trimmed.  | [optional] 
 **status** | [**List[AppInstanceStatus]**](AppInstanceStatus.md)| A comma-separated list of app statuses. Multiple values are combined using OR logic. Example: &#x60;status&#x3D;ACTIVE,INACTIVE&#x60;.  | [optional] 
 **types** | [**List[AppInstanceSearchTypes]**](AppInstanceSearchTypes.md)| A comma-separated list of app types. Multiple values are combined using OR logic within the fixed type taxonomy. Example: &#x60;types&#x3D;SAML,OIDC,UNIVERSAL_LOGOUT&#x60;.  | [optional] 
 **labels** | [**List[str]**](str.md)| A comma-separated list of Okta Identity Governance (IGA) label IDs assigned to the app instance. Each value is a 20-character IGA label ID (for example, &#x60;lbco3v6xlwdtEX2il1d6&#x60;), not a label display name. Multiple values are combined using OR logic.  &gt; **Notes:** &gt; * &#x60;labels&#x60; is an exclusive filter. You can&#39;t combine it with &#x60;q&#x60;, &#x60;status&#x60;, or &#x60;types&#x60;. A request that passes &#x60;labels&#x60; together with any other filter returns a &#x60;400 Bad Request&#x60; response. &gt; * A request that passes &#x60;labels&#x60; requires the &#x60;okta.governance.labels.read&#x60; scope in addition to &#x60;okta.apps.read&#x60;.  | [optional] 

### Return type

**str**

### Authorization

[apiToken](../README.md#apiToken), [oauth2](../README.md#oauth2)

### HTTP request headers

 - **Content-Type**: Not defined
 - **Accept**: text/csv, application/json

### HTTP response details

| Status code | Description | Response headers |
|-------------|-------------|------------------|
**200** | CSV stream |  * Content-Disposition - Attachment filename in the form &#x60;Applications_&lt;timestamp&gt;.csv&#x60;. <br>  * Transfer-Encoding - Always &#x60;chunked&#x60;. The CSV streams in pages of at most 500 rows. <br>  |
**400** | Bad Request |  -  |
**403** | Forbidden |  -  |
**413** | Row count exceeds the 100,000-row per-org export cap. |  -  |
**429** | Too Many Requests |  -  |
**503** | Export kill switch is tripped. |  -  |

[[Back to top]](#) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to Model list]](../README.md#documentation-for-models) [[Back to README]](../README.md)

# **list_app_type_usage**
> List[AppInstanceSearchType] list_app_type_usage()

List all app types with instance counts

Lists every app integration type in the taxonomy with the number of app instances of that type in the org. Types with no matching app instances are returned with a count of `0`.

### Example

* Api Key Authentication (apiToken):
* OAuth Authentication (oauth2):

```python
import okta
from okta.models.app_instance_search_type import AppInstanceSearchType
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
    api_instance = okta.ApplicationApi(api_client)

    try:
        # List all app types with instance counts
        api_response = api_instance.list_app_type_usage()
        print("The response of ApplicationApi->list_app_type_usage:\n")
        pprint(api_response)
    except Exception as e:
        print("Exception when calling ApplicationApi->list_app_type_usage: %s\n" % e)
```



### Parameters

This endpoint does not need any parameter.

### Return type

[**List[AppInstanceSearchType]**](AppInstanceSearchType.md)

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

# **list_applications**
> List[Application] list_applications(q=q, after=after, use_optimization=use_optimization, always_include_vpn_settings=always_include_vpn_settings, limit=limit, filter=filter, expand=expand, include_non_deleted=include_non_deleted)

List all applications

Lists all apps in the org with pagination. A subset of apps can be returned that match a supported filter expression or query. The results are [paginated](/#pagination) according to the `limit` parameter. If there are multiple pages of results, the header contains a `next` link. Treat the link as an opaque value (follow it, don't parse it).  > **Note:** To list all of a member's assigned app links, use the [List all assigned app links endpoint in the User Resources API](https://developer.okta.com/docs/api/openapi/okta-management/management/tags/userresources/other/listapplinks).

### Example

* Api Key Authentication (apiToken):
* OAuth Authentication (oauth2):

```python
import okta
from okta.models.application import Application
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
    api_instance = okta.ApplicationApi(api_client)
    q = 'Okta' # str | Searches for apps with `name` or `label` properties that starts with the `q` value using the `startsWith` operation (optional)
    after = '16278919418571' # str | Specifies the [pagination](/#pagination) cursor for the next page of results. Treat this as an opaque value obtained through the `next` link relationship. (optional)
    use_optimization = False # bool | Specifies whether to use query optimization. If you specify `useOptimization=true` in the request query, the response contains a subset of app instance properties. (optional) (default to False)
    always_include_vpn_settings = False # bool | Specifies whether to include the VPN configuration for existing notifications in the result, regardless of whether VPN notifications are configured (optional) (default to False)
    limit = -1 # int | Specifies the number of results per page (optional) (default to -1)
    filter = 'status eq \"ACTIVE\"' # str | Filters apps with a supported expression for a subset of properties, such as `id`, `status`, `credentials.signing.kid`, `settings.slo.enabled`, `name`, and `spiffeTrustDomainId`. Use `spiffeTrustDomainId` with the `id` of a SPIFFE trust domain registration to list the apps whose `settings.oauthClient.spiffe_id` belongs to that trust domain. See [Filter](https://developer.okta.com/docs/api/#filter). (optional)
    expand = 'user/0oa1gjh63g214q0Hq0g4' # str | An optional parameter used for link expansion to embed more resources in the response. Only supports `expand=user/{userId}` and must be used with the `user.id eq \"{userId}\"` filter query for the same user. Returns the assigned [application user](/openapi/okta-management/management/tags/applicationusers) in the `_embedded` property. (optional)
    include_non_deleted = False # bool | Specifies whether to include non-active, but not deleted apps in the results (optional) (default to False)

    try:
        # List all applications
        api_response = api_instance.list_applications(q=q, after=after, use_optimization=use_optimization, always_include_vpn_settings=always_include_vpn_settings, limit=limit, filter=filter, expand=expand, include_non_deleted=include_non_deleted)
        print("The response of ApplicationApi->list_applications:\n")
        pprint(api_response)
    except Exception as e:
        print("Exception when calling ApplicationApi->list_applications: %s\n" % e)
```



### Parameters


Name | Type | Description  | Notes
------------- | ------------- | ------------- | -------------
 **q** | **str**| Searches for apps with &#x60;name&#x60; or &#x60;label&#x60; properties that starts with the &#x60;q&#x60; value using the &#x60;startsWith&#x60; operation | [optional] 
 **after** | **str**| Specifies the [pagination](/#pagination) cursor for the next page of results. Treat this as an opaque value obtained through the &#x60;next&#x60; link relationship. | [optional] 
 **use_optimization** | **bool**| Specifies whether to use query optimization. If you specify &#x60;useOptimization&#x3D;true&#x60; in the request query, the response contains a subset of app instance properties. | [optional] [default to False]
 **always_include_vpn_settings** | **bool**| Specifies whether to include the VPN configuration for existing notifications in the result, regardless of whether VPN notifications are configured | [optional] [default to False]
 **limit** | **int**| Specifies the number of results per page | [optional] [default to -1]
 **filter** | **str**| Filters apps with a supported expression for a subset of properties, such as &#x60;id&#x60;, &#x60;status&#x60;, &#x60;credentials.signing.kid&#x60;, &#x60;settings.slo.enabled&#x60;, &#x60;name&#x60;, and &#x60;spiffeTrustDomainId&#x60;. Use &#x60;spiffeTrustDomainId&#x60; with the &#x60;id&#x60; of a SPIFFE trust domain registration to list the apps whose &#x60;settings.oauthClient.spiffe_id&#x60; belongs to that trust domain. See [Filter](https://developer.okta.com/docs/api/#filter). | [optional] 
 **expand** | **str**| An optional parameter used for link expansion to embed more resources in the response. Only supports &#x60;expand&#x3D;user/{userId}&#x60; and must be used with the &#x60;user.id eq \&quot;{userId}\&quot;&#x60; filter query for the same user. Returns the assigned [application user](/openapi/okta-management/management/tags/applicationusers) in the &#x60;_embedded&#x60; property. | [optional] 
 **include_non_deleted** | **bool**| Specifies whether to include non-active, but not deleted apps in the results | [optional] [default to False]

### Return type

[**List[Application]**](Application.md)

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

# **list_applications_by_search**
> List[PublicAppInstance] list_applications_by_search(q=q, status=status, types=types, labels=labels, after=after, limit=limit)

List all applications that match search filters

Lists apps in the org that match the supplied typed filters.  > **Notes:** > * `labels` is an exclusive filter when IGA is enabled. You can't combine it with `q`, `status`, or `types`. A request that passes `labels` together with any other filter returns a `400 Bad Request` response. > * A request that passes `labels` requires the `okta.governance.labels.read` scope in addition to `okta.apps.read`.

### Example

* Api Key Authentication (apiToken):
* OAuth Authentication (oauth2):

```python
import okta
from okta.models.app_instance_search_types import AppInstanceSearchTypes
from okta.models.app_instance_status import AppInstanceStatus
from okta.models.public_app_instance import PublicAppInstance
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
    api_instance = okta.ApplicationApi(api_client)
    q = 'salesforce' # str | Case-insensitive substring match on app display name and instance label. Minimum 1 character; leading/trailing whitespace is trimmed.  (optional)
    status = [okta.AppInstanceStatus()] # List[AppInstanceStatus] | A comma-separated list of app statuses. Multiple values are combined using OR logic. Example: `status=ACTIVE,INACTIVE`.  (optional)
    types = [okta.AppInstanceSearchTypes()] # List[AppInstanceSearchTypes] | A comma-separated list of app types. Multiple values are combined using OR logic within the fixed type taxonomy. Example: `types=SAML,OIDC,UNIVERSAL_LOGOUT`.  (optional)
    labels = ['[\"lbco3v6xlwdtEX2il1d6\",\"lbco3v6xlwdtEX2il1d7\"]'] # List[str] | A comma-separated list of Okta Identity Governance (IGA) label IDs assigned to the app instance. Each value is a 20-character IGA label ID (for example, `lbco3v6xlwdtEX2il1d6`), not a label display name. Multiple values are combined using OR logic.  > **Notes:** > * `labels` is an exclusive filter. You can't combine it with `q`, `status`, or `types`. A request that passes `labels` together with any other filter returns a `400 Bad Request` response. > * A request that passes `labels` requires the `okta.governance.labels.read` scope in addition to `okta.apps.read`.  (optional)
    after = '16275000448691' # str | Specifies the pagination cursor for the next page of results. Treat this as an opaque value obtained through the next link relationship. See [Pagination](/#pagination). (optional)
    limit = 100 # int | Specifies the number of objects to return per page. The minimum value is `1`, the maximum value is `100`, and the default value is `100`. If there are multiple pages of results, the Link header contains a `next` link that you need to use as an opaque value (follow it, don't parse it). See [Pagination](/#pagination).  (optional) (default to 100)

    try:
        # List all applications that match search filters
        api_response = api_instance.list_applications_by_search(q=q, status=status, types=types, labels=labels, after=after, limit=limit)
        print("The response of ApplicationApi->list_applications_by_search:\n")
        pprint(api_response)
    except Exception as e:
        print("Exception when calling ApplicationApi->list_applications_by_search: %s\n" % e)
```



### Parameters


Name | Type | Description  | Notes
------------- | ------------- | ------------- | -------------
 **q** | **str**| Case-insensitive substring match on app display name and instance label. Minimum 1 character; leading/trailing whitespace is trimmed.  | [optional] 
 **status** | [**List[AppInstanceStatus]**](AppInstanceStatus.md)| A comma-separated list of app statuses. Multiple values are combined using OR logic. Example: &#x60;status&#x3D;ACTIVE,INACTIVE&#x60;.  | [optional] 
 **types** | [**List[AppInstanceSearchTypes]**](AppInstanceSearchTypes.md)| A comma-separated list of app types. Multiple values are combined using OR logic within the fixed type taxonomy. Example: &#x60;types&#x3D;SAML,OIDC,UNIVERSAL_LOGOUT&#x60;.  | [optional] 
 **labels** | [**List[str]**](str.md)| A comma-separated list of Okta Identity Governance (IGA) label IDs assigned to the app instance. Each value is a 20-character IGA label ID (for example, &#x60;lbco3v6xlwdtEX2il1d6&#x60;), not a label display name. Multiple values are combined using OR logic.  &gt; **Notes:** &gt; * &#x60;labels&#x60; is an exclusive filter. You can&#39;t combine it with &#x60;q&#x60;, &#x60;status&#x60;, or &#x60;types&#x60;. A request that passes &#x60;labels&#x60; together with any other filter returns a &#x60;400 Bad Request&#x60; response. &gt; * A request that passes &#x60;labels&#x60; requires the &#x60;okta.governance.labels.read&#x60; scope in addition to &#x60;okta.apps.read&#x60;.  | [optional] 
 **after** | **str**| Specifies the pagination cursor for the next page of results. Treat this as an opaque value obtained through the next link relationship. See [Pagination](/#pagination). | [optional] 
 **limit** | **int**| Specifies the number of objects to return per page. The minimum value is &#x60;1&#x60;, the maximum value is &#x60;100&#x60;, and the default value is &#x60;100&#x60;. If there are multiple pages of results, the Link header contains a &#x60;next&#x60; link that you need to use as an opaque value (follow it, don&#39;t parse it). See [Pagination](/#pagination).  | [optional] [default to 100]

### Return type

[**List[PublicAppInstance]**](PublicAppInstance.md)

### Authorization

[apiToken](../README.md#apiToken), [oauth2](../README.md#oauth2)

### HTTP request headers

 - **Content-Type**: Not defined
 - **Accept**: application/json

### HTTP response details

| Status code | Description | Response headers |
|-------------|-------------|------------------|
**200** | Success |  * Link - Pagination links per [RFC 5988](https://tools.ietf.org/html/rfc5988). Contains a &#x60;rel&#x3D;\&quot;next\&quot;&#x60; link when more results are available; omitted on the last page.  <br>  |
**400** | Bad Request |  -  |
**403** | Forbidden |  -  |
**429** | Too Many Requests |  -  |

[[Back to top]](#) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to Model list]](../README.md#documentation-for-models) [[Back to README]](../README.md)

# **replace_application**
> Application replace_application(app_id, application)

Replace an application

Replaces properties for an application > **Notes:** > * All required properties must be specified in the request body > * You can't modify system-assigned properties, such as `id`, `name`, `status`, `created`, and `lastUpdated`. The values for these properties in the PUT request body are ignored. 

### Example

* Api Key Authentication (apiToken):
* OAuth Authentication (oauth2):

```python
import okta
from okta.models.application import Application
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
    api_instance = okta.ApplicationApi(api_client)
    app_id = '0oafxqCAJWWGELFTYASJ' # str | Application ID
    application = okta.Application() # Application | 

    try:
        # Replace an application
        api_response = api_instance.replace_application(app_id, application)
        print("The response of ApplicationApi->replace_application:\n")
        pprint(api_response)
    except Exception as e:
        print("Exception when calling ApplicationApi->replace_application: %s\n" % e)
```



### Parameters


Name | Type | Description  | Notes
------------- | ------------- | ------------- | -------------
 **app_id** | **str**| Application ID | 
 **application** | [**Application**](Application.md)|  | 

### Return type

[**Application**](Application.md)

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

