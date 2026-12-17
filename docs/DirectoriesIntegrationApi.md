# okta.DirectoriesIntegrationApi

All URIs are relative to *https://subdomain.okta.com*

Method | HTTP request | Description
------------- | ------------- | -------------
[**get_group_attribute_query_result**](DirectoriesIntegrationApi.md#get_group_attribute_query_result) | **GET** /api/v1/directories/{appInstanceId}/groups/{groupId}/query/{resultId} | Retrieve the results of an AD group query
[**invoke_remote_script**](DirectoriesIntegrationApi.md#invoke_remote_script) | **POST** /api/v1/directories/{appInstanceId}/invoke-remote-script | Invoke a remote script on the AD agent
[**submit_group_attribute_query**](DirectoriesIntegrationApi.md#submit_group_attribute_query) | **POST** /api/v1/directories/{appInstanceId}/groups/{groupId}/query | Submit a query for AD Group
[**update_group_membership**](DirectoriesIntegrationApi.md#update_group_membership) | **POST** /api/v1/directories/{appInstanceId}/groups/modify | Update an external directory group membership


# **get_group_attribute_query_result**
> GroupProfileResult get_group_attribute_query_result(app_instance_id, group_id, result_id)

Retrieve the results of an AD group query

Retrieves the results of the requested Active Directory (AD) group attributes using the `resultId` returned from the `POST /api/v1/directories/{appInstanceId}/groups/{groupId}/query` call. If the operation has expired or if the `resultId` is invalid, returns a `404` status.

### Example

* OAuth Authentication (oauth2):

```python
import okta
from okta.models.group_profile_result import GroupProfileResult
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
    api_instance = okta.DirectoriesIntegrationApi(api_client)
    app_instance_id = '00a1xucgTZFrziXg10g4' # str | ID of the AD instance in Okta
    group_id = '00g1xucgTZFrziXg10g4' # str | ID of the Okta group
    result_id = 'result_id_example' # str | The unique identifier returned by the initial POST request (`POST /api/v1/directories/{appInstanceId}/groups/{groupId}/query`)

    try:
        # Retrieve the results of an AD group query
        api_response = api_instance.get_group_attribute_query_result(app_instance_id, group_id, result_id)
        print("The response of DirectoriesIntegrationApi->get_group_attribute_query_result:\n")
        pprint(api_response)
    except Exception as e:
        print("Exception when calling DirectoriesIntegrationApi->get_group_attribute_query_result: %s\n" % e)
```



### Parameters


Name | Type | Description  | Notes
------------- | ------------- | ------------- | -------------
 **app_instance_id** | **str**| ID of the AD instance in Okta | 
 **group_id** | **str**| ID of the Okta group | 
 **result_id** | **str**| The unique identifier returned by the initial POST request (&#x60;POST /api/v1/directories/{appInstanceId}/groups/{groupId}/query&#x60;) | 

### Return type

[**GroupProfileResult**](GroupProfileResult.md)

### Authorization

[oauth2](../README.md#oauth2)

### HTTP request headers

 - **Content-Type**: Not defined
 - **Accept**: application/json

### HTTP response details

| Status code | Description | Response headers |
|-------------|-------------|------------------|
**200** | OK. Returns the group profile. |  -  |
**202** | Accepted. Query is still in progress. |  -  |
**404** | Not Found |  -  |

[[Back to top]](#) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to Model list]](../README.md#documentation-for-models) [[Back to README]](../README.md)

# **invoke_remote_script**
> ScriptInvokeResponse invoke_remote_script(app_instance_id, script_invoke_request=script_invoke_request)

Invoke a remote script on the AD agent

Invokes a pre-configured, cryptographically signed script on demand against an on-premises Active Directory environment via the Okta AD agent.  The optional payload is forwarded to the script on the agent.

### Example

* OAuth Authentication (oauth2):

```python
import okta
from okta.models.script_invoke_request import ScriptInvokeRequest
from okta.models.script_invoke_response import ScriptInvokeResponse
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
    api_instance = okta.DirectoriesIntegrationApi(api_client)
    app_instance_id = '00a1xucgTZFrziXg10g4' # str | ID of the AD instance in Okta
    script_invoke_request = okta.ScriptInvokeRequest() # ScriptInvokeRequest |  (optional)

    try:
        # Invoke a remote script on the AD agent
        api_response = api_instance.invoke_remote_script(app_instance_id, script_invoke_request=script_invoke_request)
        print("The response of DirectoriesIntegrationApi->invoke_remote_script:\n")
        pprint(api_response)
    except Exception as e:
        print("Exception when calling DirectoriesIntegrationApi->invoke_remote_script: %s\n" % e)
```



### Parameters


Name | Type | Description  | Notes
------------- | ------------- | ------------- | -------------
 **app_instance_id** | **str**| ID of the AD instance in Okta | 
 **script_invoke_request** | [**ScriptInvokeRequest**](ScriptInvokeRequest.md)|  | [optional] 

### Return type

[**ScriptInvokeResponse**](ScriptInvokeResponse.md)

### Authorization

[oauth2](../README.md#oauth2)

### HTTP request headers

 - **Content-Type**: application/json
 - **Accept**: application/json

### HTTP response details

| Status code | Description | Response headers |
|-------------|-------------|------------------|
**202** | Accepted. Script invocation request accepted. |  -  |
**400** | Bad Request |  -  |
**403** | Forbidden. Access denied or the feature is not enabled. |  -  |
**429** | Too Many Requests |  -  |
**503** | Service Unavailable. No healthy agent is available. |  -  |
**504** | Gateway Timeout. Timed out waiting for the agent to respond. |  -  |

[[Back to top]](#) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to Model list]](../README.md#documentation-for-models) [[Back to README]](../README.md)

# **submit_group_attribute_query**
> GroupQueryResponse submit_group_attribute_query(app_instance_id, group_id, group_query_request)

Submit a query for AD Group

Submits a query search on the on-premises agent to asynchronously fetch specific Active Directory (AD) attributes for a group. Returns a `resultId` that is used to poll for the results.

### Example

* OAuth Authentication (oauth2):

```python
import okta
from okta.models.group_query_request import GroupQueryRequest
from okta.models.group_query_response import GroupQueryResponse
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
    api_instance = okta.DirectoriesIntegrationApi(api_client)
    app_instance_id = '00a1xucgTZFrziXg10g4' # str | ID of the AD instance in Okta
    group_id = '00g1xucgTZFrziXg10g4' # str | ID of the Okta group
    group_query_request = okta.GroupQueryRequest() # GroupQueryRequest | 

    try:
        # Submit a query for AD Group
        api_response = api_instance.submit_group_attribute_query(app_instance_id, group_id, group_query_request)
        print("The response of DirectoriesIntegrationApi->submit_group_attribute_query:\n")
        pprint(api_response)
    except Exception as e:
        print("Exception when calling DirectoriesIntegrationApi->submit_group_attribute_query: %s\n" % e)
```



### Parameters


Name | Type | Description  | Notes
------------- | ------------- | ------------- | -------------
 **app_instance_id** | **str**| ID of the AD instance in Okta | 
 **group_id** | **str**| ID of the Okta group | 
 **group_query_request** | [**GroupQueryRequest**](GroupQueryRequest.md)|  | 

### Return type

[**GroupQueryResponse**](GroupQueryResponse.md)

### Authorization

[oauth2](../README.md#oauth2)

### HTTP request headers

 - **Content-Type**: application/json
 - **Accept**: application/json

### HTTP response details

| Status code | Description | Response headers |
|-------------|-------------|------------------|
**202** | Accepted. Query initiated. |  -  |
**400** | Bad Request |  -  |
**403** | Forbidden |  -  |
**404** | Not Found |  -  |
**502** | There are no connected agents. |  -  |
**504** | Timed out waiting for agent |  -  |

[[Back to top]](#) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to Model list]](../README.md#documentation-for-models) [[Back to README]](../README.md)

# **update_group_membership**
> Success update_group_membership(app_instance_id, agent_action)

Update an external directory group membership

Updates an Active Directory or LDAP  group membership directly in the Active Directory or LDAP server.  You can add or remove users from groups based on their identity and access requirements. This ensures that changes made to user access in Okta are reflected in AD or LDAP. When you use Okta Access Certifications to revoke a user's membership to an AD or LDAP group, the removal is reflected in AD or LDAP.  See [AD Bidirectional Group Management](https://help.okta.com/okta_help.htm?type=oie&id=ad-bidirectional-group-mgmt) and [LDAP Bidirectional Group Management](https://help.okta.com/okta_help.htm?type=oie&id=ldap-bidirectional-group-mgmt).

### Example

* OAuth Authentication (oauth2):

```python
import okta
from okta.models.agent_action import AgentAction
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

configuration.access_token = os.environ["ACCESS_TOKEN"]

# Enter a context with an instance of the API client
with okta.ApiClient(configuration) as api_client:
    # Create an instance of the API class
    api_instance = okta.DirectoriesIntegrationApi(api_client)
    app_instance_id = 'app_instance_id_example' # str | ID of the Active Directory or LDAP app instance in Okta
    agent_action = okta.AgentAction() # AgentAction | 

    try:
        # Update an external directory group membership
        api_response = api_instance.update_group_membership(app_instance_id, agent_action)
        print("The response of DirectoriesIntegrationApi->update_group_membership:\n")
        pprint(api_response)
    except Exception as e:
        print("Exception when calling DirectoriesIntegrationApi->update_group_membership: %s\n" % e)
```



### Parameters


Name | Type | Description  | Notes
------------- | ------------- | ------------- | -------------
 **app_instance_id** | **str**| ID of the Active Directory or LDAP app instance in Okta | 
 **agent_action** | [**AgentAction**](AgentAction.md)|  | 

### Return type

[**Success**](Success.md)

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
**403** | Forbidden |  -  |
**404** | Not Found |  -  |
**502** | There are no connected agents. |  -  |
**504** | Timed out waiting for agent |  -  |

[[Back to top]](#) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to Model list]](../README.md#documentation-for-models) [[Back to README]](../README.md)

