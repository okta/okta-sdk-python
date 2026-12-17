# okta.PolicyBranchApi

All URIs are relative to *https://subdomain.okta.com*

Method | HTTP request | Description
------------- | ------------- | -------------
[**activate_policy_branch_rule**](PolicyBranchApi.md#activate_policy_branch_rule) | **POST** /api/v1/policies/{policyId}/branches/{branchId}/rules/{ruleId}/lifecycle/activate | Activate a policy branch rule
[**create_policy_branch**](PolicyBranchApi.md#create_policy_branch) | **POST** /api/v1/policies/{policyId}/branches | Create a policy branch
[**create_policy_branch_rule**](PolicyBranchApi.md#create_policy_branch_rule) | **POST** /api/v1/policies/{policyId}/branches/{branchId}/rules | Create a policy branch rule
[**deactivate_policy_branch_rule**](PolicyBranchApi.md#deactivate_policy_branch_rule) | **POST** /api/v1/policies/{policyId}/branches/{branchId}/rules/{ruleId}/lifecycle/deactivate | Deactivate a policy branch rule
[**delete_policy_branch**](PolicyBranchApi.md#delete_policy_branch) | **DELETE** /api/v1/policies/{policyId}/branches/{branchId} | Delete a policy branch
[**delete_policy_branch_rule**](PolicyBranchApi.md#delete_policy_branch_rule) | **DELETE** /api/v1/policies/{policyId}/branches/{branchId}/rules/{ruleId} | Delete a policy branch rule
[**get_policy_branch**](PolicyBranchApi.md#get_policy_branch) | **GET** /api/v1/policies/{policyId}/branches/{branchId} | Retrieve a policy branch
[**get_policy_branch_rule**](PolicyBranchApi.md#get_policy_branch_rule) | **GET** /api/v1/policies/{policyId}/branches/{branchId}/rules/{ruleId} | Retrieve a policy branch rule
[**get_policy_history_entry**](PolicyBranchApi.md#get_policy_history_entry) | **GET** /api/v1/policies/{policyId}/history/{branchId} | Retrieve a policy history entry
[**list_policy_branch_rules**](PolicyBranchApi.md#list_policy_branch_rules) | **GET** /api/v1/policies/{policyId}/branches/{branchId}/rules | List all policy branch rules
[**list_policy_branches**](PolicyBranchApi.md#list_policy_branches) | **GET** /api/v1/policies/{policyId}/branches | List all policy branches
[**list_policy_history**](PolicyBranchApi.md#list_policy_history) | **GET** /api/v1/policies/{policyId}/history | List the policy&#39;s branch history
[**list_policy_history_branch_rules**](PolicyBranchApi.md#list_policy_history_branch_rules) | **GET** /api/v1/policies/{policyId}/history/{branchId}/rules | List all rules in a policy history entry
[**preview_policy_branch_promotion**](PolicyBranchApi.md#preview_policy_branch_promotion) | **GET** /api/v1/policies/{policyId}/branches/{branchId}/lifecycle/promote/preview | Preview a policy branch promotion
[**promote_policy_branch**](PolicyBranchApi.md#promote_policy_branch) | **POST** /api/v1/policies/{policyId}/branches/{branchId}/lifecycle/promote | Promote a policy branch
[**replace_policy_branch**](PolicyBranchApi.md#replace_policy_branch) | **PUT** /api/v1/policies/{policyId}/branches/{branchId} | Replace a policy branch
[**replace_policy_branch_rule**](PolicyBranchApi.md#replace_policy_branch_rule) | **PUT** /api/v1/policies/{policyId}/branches/{branchId}/rules/{ruleId} | Replace a policy branch rule
[**restore_from_history**](PolicyBranchApi.md#restore_from_history) | **POST** /api/v1/policies/{policyId}/history/{branchId}/lifecycle/rollback | Restore a policy branch
[**stage_policy_branch**](PolicyBranchApi.md#stage_policy_branch) | **POST** /api/v1/policies/{policyId}/branches/{branchId}/lifecycle/stage | Stage a policy branch


# **activate_policy_branch_rule**
> activate_policy_branch_rule(policy_id, branch_id, rule_id)

Activate a policy branch rule

Activates a rule in a policy branch. Active rules are evaluated during branch monitoring and enforced when the branch is promoted to `LIVE`.  Only applicable to `ACCESS_POLICY` type policies.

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
    api_instance = okta.PolicyBranchApi(api_client)
    policy_id = 'rst1d7xus97faIAgmti0' # str | `id` of the `ACCESS_POLICY`
    branch_id = 'rsb1d7xus97faIAgmti' # str | `id` of the policy branch
    rule_id = 'ruld3hJ7jZh4fn0st0g3' # str | `id` of the policy rule

    try:
        # Activate a policy branch rule
        api_instance.activate_policy_branch_rule(policy_id, branch_id, rule_id)
    except Exception as e:
        print("Exception when calling PolicyBranchApi->activate_policy_branch_rule: %s\n" % e)
```



### Parameters


Name | Type | Description  | Notes
------------- | ------------- | ------------- | -------------
 **policy_id** | **str**| &#x60;id&#x60; of the &#x60;ACCESS_POLICY&#x60; | 
 **branch_id** | **str**| &#x60;id&#x60; of the policy branch | 
 **rule_id** | **str**| &#x60;id&#x60; of the policy rule | 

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

# **create_policy_branch**
> PolicyBranch create_policy_branch(policy_id, policy_branch_request)

Create a policy branch

Creates a new branch for a policy. It's created with a `DRAFT` status.  Each policy can only have one draft or staged branch at a time. This request fails with a `409` conflict error if a `DRAFT` or `STAGED` branch already exists for the policy.  Only applicable to `ACCESS_POLICY` type policies.

### Example

* Api Key Authentication (apiToken):
* OAuth Authentication (oauth2):

```python
import okta
from okta.models.policy_branch import PolicyBranch
from okta.models.policy_branch_request import PolicyBranchRequest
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
    api_instance = okta.PolicyBranchApi(api_client)
    policy_id = 'rst1d7xus97faIAgmti0' # str | `id` of the `ACCESS_POLICY`
    policy_branch_request = okta.PolicyBranchRequest() # PolicyBranchRequest | 

    try:
        # Create a policy branch
        api_response = api_instance.create_policy_branch(policy_id, policy_branch_request)
        print("The response of PolicyBranchApi->create_policy_branch:\n")
        pprint(api_response)
    except Exception as e:
        print("Exception when calling PolicyBranchApi->create_policy_branch: %s\n" % e)
```



### Parameters


Name | Type | Description  | Notes
------------- | ------------- | ------------- | -------------
 **policy_id** | **str**| &#x60;id&#x60; of the &#x60;ACCESS_POLICY&#x60; | 
 **policy_branch_request** | [**PolicyBranchRequest**](PolicyBranchRequest.md)|  | 

### Return type

[**PolicyBranch**](PolicyBranch.md)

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
**409** | Conflict |  -  |
**429** | Too Many Requests |  -  |

[[Back to top]](#) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to Model list]](../README.md#documentation-for-models) [[Back to README]](../README.md)

# **create_policy_branch_rule**
> AccessPolicyBranchRule create_policy_branch_rule(policy_id, branch_id, access_policy_branch_rule)

Create a policy branch rule

Creates a new rule in a policy branch.  Only applicable to `ACCESS_POLICY` type policies.

### Example

* Api Key Authentication (apiToken):
* OAuth Authentication (oauth2):

```python
import okta
from okta.models.access_policy_branch_rule import AccessPolicyBranchRule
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
    api_instance = okta.PolicyBranchApi(api_client)
    policy_id = 'rst1d7xus97faIAgmti0' # str | `id` of the `ACCESS_POLICY`
    branch_id = 'rsb1d7xus97faIAgmti' # str | `id` of the policy branch
    access_policy_branch_rule = okta.AccessPolicyBranchRule() # AccessPolicyBranchRule | 

    try:
        # Create a policy branch rule
        api_response = api_instance.create_policy_branch_rule(policy_id, branch_id, access_policy_branch_rule)
        print("The response of PolicyBranchApi->create_policy_branch_rule:\n")
        pprint(api_response)
    except Exception as e:
        print("Exception when calling PolicyBranchApi->create_policy_branch_rule: %s\n" % e)
```



### Parameters


Name | Type | Description  | Notes
------------- | ------------- | ------------- | -------------
 **policy_id** | **str**| &#x60;id&#x60; of the &#x60;ACCESS_POLICY&#x60; | 
 **branch_id** | **str**| &#x60;id&#x60; of the policy branch | 
 **access_policy_branch_rule** | [**AccessPolicyBranchRule**](AccessPolicyBranchRule.md)|  | 

### Return type

[**AccessPolicyBranchRule**](AccessPolicyBranchRule.md)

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

# **deactivate_policy_branch_rule**
> deactivate_policy_branch_rule(policy_id, branch_id, rule_id)

Deactivate a policy branch rule

Deactivates a rule in a policy branch. Inactive rules are excluded from monitoring evaluation and won't be enforced if the branch is promoted to `LIVE`.  Only applicable to `ACCESS_POLICY` type policies.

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
    api_instance = okta.PolicyBranchApi(api_client)
    policy_id = 'rst1d7xus97faIAgmti0' # str | `id` of the `ACCESS_POLICY`
    branch_id = 'rsb1d7xus97faIAgmti' # str | `id` of the policy branch
    rule_id = 'ruld3hJ7jZh4fn0st0g3' # str | `id` of the policy rule

    try:
        # Deactivate a policy branch rule
        api_instance.deactivate_policy_branch_rule(policy_id, branch_id, rule_id)
    except Exception as e:
        print("Exception when calling PolicyBranchApi->deactivate_policy_branch_rule: %s\n" % e)
```



### Parameters


Name | Type | Description  | Notes
------------- | ------------- | ------------- | -------------
 **policy_id** | **str**| &#x60;id&#x60; of the &#x60;ACCESS_POLICY&#x60; | 
 **branch_id** | **str**| &#x60;id&#x60; of the policy branch | 
 **rule_id** | **str**| &#x60;id&#x60; of the policy rule | 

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

# **delete_policy_branch**
> delete_policy_branch(policy_id, branch_id)

Delete a policy branch

Deletes a policy branch.  You can't delete a policy branch that has a `LIVE` status. If you need to delete a `LIVE` app sign-in policy, use the Delete a policy [endpoint](https://developer.okta.com/docs/api/openapi/okta-management/management/tags/policy/other/deletepolicy) instead.  Only applicable to `ACCESS_POLICY` type policies.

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
    api_instance = okta.PolicyBranchApi(api_client)
    policy_id = 'rst1d7xus97faIAgmti0' # str | `id` of the `ACCESS_POLICY`
    branch_id = 'rsb1d7xus97faIAgmti' # str | `id` of the policy branch

    try:
        # Delete a policy branch
        api_instance.delete_policy_branch(policy_id, branch_id)
    except Exception as e:
        print("Exception when calling PolicyBranchApi->delete_policy_branch: %s\n" % e)
```



### Parameters


Name | Type | Description  | Notes
------------- | ------------- | ------------- | -------------
 **policy_id** | **str**| &#x60;id&#x60; of the &#x60;ACCESS_POLICY&#x60; | 
 **branch_id** | **str**| &#x60;id&#x60; of the policy branch | 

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

# **delete_policy_branch_rule**
> delete_policy_branch_rule(policy_id, branch_id, rule_id)

Delete a policy branch rule

Deletes a rule from a policy branch. You can't delete a rule from a `LIVE` branch. If you need to delete a rule from a `LIVE` branch, use the Delete a policy rule [endpoint](https://developer.okta.com/docs/api/openapi/okta-management/management/tags/policy/other/deletepolicyrule) instead.  Only applicable to `ACCESS_POLICY` type policies.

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
    api_instance = okta.PolicyBranchApi(api_client)
    policy_id = 'rst1d7xus97faIAgmti0' # str | `id` of the `ACCESS_POLICY`
    branch_id = 'rsb1d7xus97faIAgmti' # str | `id` of the policy branch
    rule_id = 'ruld3hJ7jZh4fn0st0g3' # str | `id` of the policy rule

    try:
        # Delete a policy branch rule
        api_instance.delete_policy_branch_rule(policy_id, branch_id, rule_id)
    except Exception as e:
        print("Exception when calling PolicyBranchApi->delete_policy_branch_rule: %s\n" % e)
```



### Parameters


Name | Type | Description  | Notes
------------- | ------------- | ------------- | -------------
 **policy_id** | **str**| &#x60;id&#x60; of the &#x60;ACCESS_POLICY&#x60; | 
 **branch_id** | **str**| &#x60;id&#x60; of the policy branch | 
 **rule_id** | **str**| &#x60;id&#x60; of the policy rule | 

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

# **get_policy_branch**
> PolicyBranch get_policy_branch(policy_id, branch_id)

Retrieve a policy branch

Retrieves a specific branch for a policy by branch ID.  Only applicable to `ACCESS_POLICY` type policies.

### Example

* Api Key Authentication (apiToken):
* OAuth Authentication (oauth2):

```python
import okta
from okta.models.policy_branch import PolicyBranch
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
    api_instance = okta.PolicyBranchApi(api_client)
    policy_id = 'rst1d7xus97faIAgmti0' # str | `id` of the `ACCESS_POLICY`
    branch_id = 'rsb1d7xus97faIAgmti' # str | `id` of the policy branch

    try:
        # Retrieve a policy branch
        api_response = api_instance.get_policy_branch(policy_id, branch_id)
        print("The response of PolicyBranchApi->get_policy_branch:\n")
        pprint(api_response)
    except Exception as e:
        print("Exception when calling PolicyBranchApi->get_policy_branch: %s\n" % e)
```



### Parameters


Name | Type | Description  | Notes
------------- | ------------- | ------------- | -------------
 **policy_id** | **str**| &#x60;id&#x60; of the &#x60;ACCESS_POLICY&#x60; | 
 **branch_id** | **str**| &#x60;id&#x60; of the policy branch | 

### Return type

[**PolicyBranch**](PolicyBranch.md)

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

# **get_policy_branch_rule**
> AccessPolicyBranchRule get_policy_branch_rule(policy_id, branch_id, rule_id)

Retrieve a policy branch rule

Retrieves a specific rule from a policy branch by rule ID.  Only applicable to `ACCESS_POLICY` type policies.

### Example

* Api Key Authentication (apiToken):
* OAuth Authentication (oauth2):

```python
import okta
from okta.models.access_policy_branch_rule import AccessPolicyBranchRule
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
    api_instance = okta.PolicyBranchApi(api_client)
    policy_id = 'rst1d7xus97faIAgmti0' # str | `id` of the `ACCESS_POLICY`
    branch_id = 'rsb1d7xus97faIAgmti' # str | `id` of the policy branch
    rule_id = 'ruld3hJ7jZh4fn0st0g3' # str | `id` of the policy rule

    try:
        # Retrieve a policy branch rule
        api_response = api_instance.get_policy_branch_rule(policy_id, branch_id, rule_id)
        print("The response of PolicyBranchApi->get_policy_branch_rule:\n")
        pprint(api_response)
    except Exception as e:
        print("Exception when calling PolicyBranchApi->get_policy_branch_rule: %s\n" % e)
```



### Parameters


Name | Type | Description  | Notes
------------- | ------------- | ------------- | -------------
 **policy_id** | **str**| &#x60;id&#x60; of the &#x60;ACCESS_POLICY&#x60; | 
 **branch_id** | **str**| &#x60;id&#x60; of the policy branch | 
 **rule_id** | **str**| &#x60;id&#x60; of the policy rule | 

### Return type

[**AccessPolicyBranchRule**](AccessPolicyBranchRule.md)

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

# **get_policy_history_entry**
> PolicyHistoryEntry get_policy_history_entry(policy_id, branch_id)

Retrieve a policy history entry

Retrieves a single previously live policy branch from the policy's branch history.  Only applicable to `ACCESS_POLICY` type policies.

### Example

* Api Key Authentication (apiToken):
* OAuth Authentication (oauth2):

```python
import okta
from okta.models.policy_history_entry import PolicyHistoryEntry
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
    api_instance = okta.PolicyBranchApi(api_client)
    policy_id = 'rst1d7xus97faIAgmti0' # str | `id` of the `ACCESS_POLICY`
    branch_id = 'rsb1d7xus97faIAgmti' # str | `id` of the policy branch

    try:
        # Retrieve a policy history entry
        api_response = api_instance.get_policy_history_entry(policy_id, branch_id)
        print("The response of PolicyBranchApi->get_policy_history_entry:\n")
        pprint(api_response)
    except Exception as e:
        print("Exception when calling PolicyBranchApi->get_policy_history_entry: %s\n" % e)
```



### Parameters


Name | Type | Description  | Notes
------------- | ------------- | ------------- | -------------
 **policy_id** | **str**| &#x60;id&#x60; of the &#x60;ACCESS_POLICY&#x60; | 
 **branch_id** | **str**| &#x60;id&#x60; of the policy branch | 

### Return type

[**PolicyHistoryEntry**](PolicyHistoryEntry.md)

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

# **list_policy_branch_rules**
> List[AccessPolicyBranchRule] list_policy_branch_rules(policy_id, branch_id)

List all policy branch rules

Lists all the rules of a policy in a branch.  Only applicable to `ACCESS_POLICY` type policies.

### Example

* Api Key Authentication (apiToken):
* OAuth Authentication (oauth2):

```python
import okta
from okta.models.access_policy_branch_rule import AccessPolicyBranchRule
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
    api_instance = okta.PolicyBranchApi(api_client)
    policy_id = 'rst1d7xus97faIAgmti0' # str | `id` of the `ACCESS_POLICY`
    branch_id = 'rsb1d7xus97faIAgmti' # str | `id` of the policy branch

    try:
        # List all policy branch rules
        api_response = api_instance.list_policy_branch_rules(policy_id, branch_id)
        print("The response of PolicyBranchApi->list_policy_branch_rules:\n")
        pprint(api_response)
    except Exception as e:
        print("Exception when calling PolicyBranchApi->list_policy_branch_rules: %s\n" % e)
```



### Parameters


Name | Type | Description  | Notes
------------- | ------------- | ------------- | -------------
 **policy_id** | **str**| &#x60;id&#x60; of the &#x60;ACCESS_POLICY&#x60; | 
 **branch_id** | **str**| &#x60;id&#x60; of the policy branch | 

### Return type

[**List[AccessPolicyBranchRule]**](AccessPolicyBranchRule.md)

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

# **list_policy_branches**
> List[PolicyBranch] list_policy_branches(policy_id)

List all policy branches

Lists all branches for a policy. All branches, including `LIVE` and `STAGED` or `DRAFT` branches, are returned in the response.  Only applicable to `ACCESS_POLICY` type policies.

### Example

* Api Key Authentication (apiToken):
* OAuth Authentication (oauth2):

```python
import okta
from okta.models.policy_branch import PolicyBranch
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
    api_instance = okta.PolicyBranchApi(api_client)
    policy_id = 'rst1d7xus97faIAgmti0' # str | `id` of the `ACCESS_POLICY`

    try:
        # List all policy branches
        api_response = api_instance.list_policy_branches(policy_id)
        print("The response of PolicyBranchApi->list_policy_branches:\n")
        pprint(api_response)
    except Exception as e:
        print("Exception when calling PolicyBranchApi->list_policy_branches: %s\n" % e)
```



### Parameters


Name | Type | Description  | Notes
------------- | ------------- | ------------- | -------------
 **policy_id** | **str**| &#x60;id&#x60; of the &#x60;ACCESS_POLICY&#x60; | 

### Return type

[**List[PolicyBranch]**](PolicyBranch.md)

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

# **list_policy_history**
> List[PolicyHistoryEntry] list_policy_history(policy_id)

List the policy's branch history

Lists all previously live policy branches for a policy, ordered from newest to oldest (in descending order from the most recently archived live branch).  Only applicable to `ACCESS_POLICY` type policies.

### Example

* Api Key Authentication (apiToken):
* OAuth Authentication (oauth2):

```python
import okta
from okta.models.policy_history_entry import PolicyHistoryEntry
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
    api_instance = okta.PolicyBranchApi(api_client)
    policy_id = 'rst1d7xus97faIAgmti0' # str | `id` of the `ACCESS_POLICY`

    try:
        # List the policy's branch history
        api_response = api_instance.list_policy_history(policy_id)
        print("The response of PolicyBranchApi->list_policy_history:\n")
        pprint(api_response)
    except Exception as e:
        print("Exception when calling PolicyBranchApi->list_policy_history: %s\n" % e)
```



### Parameters


Name | Type | Description  | Notes
------------- | ------------- | ------------- | -------------
 **policy_id** | **str**| &#x60;id&#x60; of the &#x60;ACCESS_POLICY&#x60; | 

### Return type

[**List[PolicyHistoryEntry]**](PolicyHistoryEntry.md)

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

# **list_policy_history_branch_rules**
> List[AccessPolicyBranchRule] list_policy_history_branch_rules(policy_id, branch_id)

List all rules in a policy history entry

Lists all the rules of a policy in a previously live branch from the policy's branch history.  Only applicable to `ACCESS_POLICY` type policies.

### Example

* Api Key Authentication (apiToken):
* OAuth Authentication (oauth2):

```python
import okta
from okta.models.access_policy_branch_rule import AccessPolicyBranchRule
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
    api_instance = okta.PolicyBranchApi(api_client)
    policy_id = 'rst1d7xus97faIAgmti0' # str | `id` of the `ACCESS_POLICY`
    branch_id = 'rsb1d7xus97faIAgmti' # str | `id` of the policy branch

    try:
        # List all rules in a policy history entry
        api_response = api_instance.list_policy_history_branch_rules(policy_id, branch_id)
        print("The response of PolicyBranchApi->list_policy_history_branch_rules:\n")
        pprint(api_response)
    except Exception as e:
        print("Exception when calling PolicyBranchApi->list_policy_history_branch_rules: %s\n" % e)
```



### Parameters


Name | Type | Description  | Notes
------------- | ------------- | ------------- | -------------
 **policy_id** | **str**| &#x60;id&#x60; of the &#x60;ACCESS_POLICY&#x60; | 
 **branch_id** | **str**| &#x60;id&#x60; of the policy branch | 

### Return type

[**List[AccessPolicyBranchRule]**](AccessPolicyBranchRule.md)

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

# **preview_policy_branch_promotion**
> PolicyBranchPromotePreview preview_policy_branch_promotion(policy_id, branch_id)

Preview a policy branch promotion

Previews whether promoting a `DRAFT` or `STAGED` branch to `LIVE` results in a conflict. `liveBranchModified: true` is returned in the response if the current `LIVE` branch has been modified since the branch was created.  Only applicable to `ACCESS_POLICY` type policies.

### Example

* Api Key Authentication (apiToken):
* OAuth Authentication (oauth2):

```python
import okta
from okta.models.policy_branch_promote_preview import PolicyBranchPromotePreview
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
    api_instance = okta.PolicyBranchApi(api_client)
    policy_id = 'rst1d7xus97faIAgmti0' # str | `id` of the `ACCESS_POLICY`
    branch_id = 'rsb1d7xus97faIAgmti' # str | `id` of the policy branch

    try:
        # Preview a policy branch promotion
        api_response = api_instance.preview_policy_branch_promotion(policy_id, branch_id)
        print("The response of PolicyBranchApi->preview_policy_branch_promotion:\n")
        pprint(api_response)
    except Exception as e:
        print("Exception when calling PolicyBranchApi->preview_policy_branch_promotion: %s\n" % e)
```



### Parameters


Name | Type | Description  | Notes
------------- | ------------- | ------------- | -------------
 **policy_id** | **str**| &#x60;id&#x60; of the &#x60;ACCESS_POLICY&#x60; | 
 **branch_id** | **str**| &#x60;id&#x60; of the policy branch | 

### Return type

[**PolicyBranchPromotePreview**](PolicyBranchPromotePreview.md)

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

# **promote_policy_branch**
> PolicyBranch promote_policy_branch(policy_id, branch_id, ignore_conflict=ignore_conflict, policy_branch_comments_request=policy_branch_comments_request)

Promote a policy branch

Promotes a `DRAFT` or `STAGED` branch to `LIVE` status, replacing the existing live branch. You can only have one `LIVE` branch for a policy at a time.  If the current `LIVE` branch has been modified since this branch was created, the request returns a `409` conflict error. Use the `ignoreConflict=true` query parameter to promote anyway and overwrite those changes.  Only applicable to `ACCESS_POLICY` type policies.

### Example

* Api Key Authentication (apiToken):
* OAuth Authentication (oauth2):

```python
import okta
from okta.models.policy_branch import PolicyBranch
from okta.models.policy_branch_comments_request import PolicyBranchCommentsRequest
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
    api_instance = okta.PolicyBranchApi(api_client)
    policy_id = 'rst1d7xus97faIAgmti0' # str | `id` of the `ACCESS_POLICY`
    branch_id = 'rsb1d7xus97faIAgmti' # str | `id` of the policy branch
    ignore_conflict = False # bool | If you set it as `true`, the specified branch is promoted, even if the current `LIVE` branch has been modified since the promotion branch was created. Any differences between the two branches are overwritten by the branch that's promoted. (optional) (default to False)
    policy_branch_comments_request = okta.PolicyBranchCommentsRequest() # PolicyBranchCommentsRequest |  (optional)

    try:
        # Promote a policy branch
        api_response = api_instance.promote_policy_branch(policy_id, branch_id, ignore_conflict=ignore_conflict, policy_branch_comments_request=policy_branch_comments_request)
        print("The response of PolicyBranchApi->promote_policy_branch:\n")
        pprint(api_response)
    except Exception as e:
        print("Exception when calling PolicyBranchApi->promote_policy_branch: %s\n" % e)
```



### Parameters


Name | Type | Description  | Notes
------------- | ------------- | ------------- | -------------
 **policy_id** | **str**| &#x60;id&#x60; of the &#x60;ACCESS_POLICY&#x60; | 
 **branch_id** | **str**| &#x60;id&#x60; of the policy branch | 
 **ignore_conflict** | **bool**| If you set it as &#x60;true&#x60;, the specified branch is promoted, even if the current &#x60;LIVE&#x60; branch has been modified since the promotion branch was created. Any differences between the two branches are overwritten by the branch that&#39;s promoted. | [optional] [default to False]
 **policy_branch_comments_request** | [**PolicyBranchCommentsRequest**](PolicyBranchCommentsRequest.md)|  | [optional] 

### Return type

[**PolicyBranch**](PolicyBranch.md)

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
**409** | Conflict |  -  |
**429** | Too Many Requests |  -  |

[[Back to top]](#) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to Model list]](../README.md#documentation-for-models) [[Back to README]](../README.md)

# **replace_policy_branch**
> PolicyBranch replace_policy_branch(policy_id, branch_id, policy_branch_replace_request)

Replace a policy branch

Replaces the name, description, or comments of a policy branch.  You can update the monitoring time period of `STAGED` branches with this endpoint.  Only applicable to `ACCESS_POLICY` type policies.

### Example

* Api Key Authentication (apiToken):
* OAuth Authentication (oauth2):

```python
import okta
from okta.models.policy_branch import PolicyBranch
from okta.models.policy_branch_replace_request import PolicyBranchReplaceRequest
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
    api_instance = okta.PolicyBranchApi(api_client)
    policy_id = 'rst1d7xus97faIAgmti0' # str | `id` of the `ACCESS_POLICY`
    branch_id = 'rsb1d7xus97faIAgmti' # str | `id` of the policy branch
    policy_branch_replace_request = okta.PolicyBranchReplaceRequest() # PolicyBranchReplaceRequest | 

    try:
        # Replace a policy branch
        api_response = api_instance.replace_policy_branch(policy_id, branch_id, policy_branch_replace_request)
        print("The response of PolicyBranchApi->replace_policy_branch:\n")
        pprint(api_response)
    except Exception as e:
        print("Exception when calling PolicyBranchApi->replace_policy_branch: %s\n" % e)
```



### Parameters


Name | Type | Description  | Notes
------------- | ------------- | ------------- | -------------
 **policy_id** | **str**| &#x60;id&#x60; of the &#x60;ACCESS_POLICY&#x60; | 
 **branch_id** | **str**| &#x60;id&#x60; of the policy branch | 
 **policy_branch_replace_request** | [**PolicyBranchReplaceRequest**](PolicyBranchReplaceRequest.md)|  | 

### Return type

[**PolicyBranch**](PolicyBranch.md)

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

# **replace_policy_branch_rule**
> AccessPolicyBranchRule replace_policy_branch_rule(policy_id, branch_id, rule_id, access_policy_branch_rule)

Replace a policy branch rule

Replaces a rule in a policy branch.  Only applicable to `ACCESS_POLICY` type policies.

### Example

* Api Key Authentication (apiToken):
* OAuth Authentication (oauth2):

```python
import okta
from okta.models.access_policy_branch_rule import AccessPolicyBranchRule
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
    api_instance = okta.PolicyBranchApi(api_client)
    policy_id = 'rst1d7xus97faIAgmti0' # str | `id` of the `ACCESS_POLICY`
    branch_id = 'rsb1d7xus97faIAgmti' # str | `id` of the policy branch
    rule_id = 'ruld3hJ7jZh4fn0st0g3' # str | `id` of the policy rule
    access_policy_branch_rule = okta.AccessPolicyBranchRule() # AccessPolicyBranchRule | 

    try:
        # Replace a policy branch rule
        api_response = api_instance.replace_policy_branch_rule(policy_id, branch_id, rule_id, access_policy_branch_rule)
        print("The response of PolicyBranchApi->replace_policy_branch_rule:\n")
        pprint(api_response)
    except Exception as e:
        print("Exception when calling PolicyBranchApi->replace_policy_branch_rule: %s\n" % e)
```



### Parameters


Name | Type | Description  | Notes
------------- | ------------- | ------------- | -------------
 **policy_id** | **str**| &#x60;id&#x60; of the &#x60;ACCESS_POLICY&#x60; | 
 **branch_id** | **str**| &#x60;id&#x60; of the policy branch | 
 **rule_id** | **str**| &#x60;id&#x60; of the policy rule | 
 **access_policy_branch_rule** | [**AccessPolicyBranchRule**](AccessPolicyBranchRule.md)|  | 

### Return type

[**AccessPolicyBranchRule**](AccessPolicyBranchRule.md)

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

# **restore_from_history**
> PolicyBranch restore_from_history(policy_id, branch_id, policy_branch_comments_request=policy_branch_comments_request)

Restore a policy branch

Restores a previously live branch from the policy's branch history back to `LIVE` status, replacing the current `LIVE` branch.  Only applicable to `ACCESS_POLICY` type policies.

### Example

* Api Key Authentication (apiToken):
* OAuth Authentication (oauth2):

```python
import okta
from okta.models.policy_branch import PolicyBranch
from okta.models.policy_branch_comments_request import PolicyBranchCommentsRequest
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
    api_instance = okta.PolicyBranchApi(api_client)
    policy_id = 'rst1d7xus97faIAgmti0' # str | `id` of the `ACCESS_POLICY`
    branch_id = 'rsb1d7xus97faIAgmti' # str | `id` of the policy branch
    policy_branch_comments_request = okta.PolicyBranchCommentsRequest() # PolicyBranchCommentsRequest |  (optional)

    try:
        # Restore a policy branch
        api_response = api_instance.restore_from_history(policy_id, branch_id, policy_branch_comments_request=policy_branch_comments_request)
        print("The response of PolicyBranchApi->restore_from_history:\n")
        pprint(api_response)
    except Exception as e:
        print("Exception when calling PolicyBranchApi->restore_from_history: %s\n" % e)
```



### Parameters


Name | Type | Description  | Notes
------------- | ------------- | ------------- | -------------
 **policy_id** | **str**| &#x60;id&#x60; of the &#x60;ACCESS_POLICY&#x60; | 
 **branch_id** | **str**| &#x60;id&#x60; of the policy branch | 
 **policy_branch_comments_request** | [**PolicyBranchCommentsRequest**](PolicyBranchCommentsRequest.md)|  | [optional] 

### Return type

[**PolicyBranch**](PolicyBranch.md)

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

# **stage_policy_branch**
> PolicyBranch stage_policy_branch(policy_id, branch_id, policy_branch_stage_request=policy_branch_stage_request)

Stage a policy branch

Stages a `DRAFT` branch, changing its status to `STAGED`.  After a policy branch is `STAGED`, you can then enable monitoring of the branch by setting a value for [`expiry`](/openapi/okta-management/management/tags/policybranch/other/stagepolicybranch#other/stagepolicybranch/t=request&path=settings/monitoring/expiry). When monitoring is enabled, the staged policy branch is evaluated and you can see how the policy rules behave and impact your users before pushing the branch to live. To view monitoring data for the policy branch, see [Use the Policy Insights Dashboard](https://help.okta.com/okta_help.htm?type=oie&id=policy-insights-dashboard).  Only applicable to `ACCESS_POLICY` type policies.

### Example

* Api Key Authentication (apiToken):
* OAuth Authentication (oauth2):

```python
import okta
from okta.models.policy_branch import PolicyBranch
from okta.models.policy_branch_stage_request import PolicyBranchStageRequest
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
    api_instance = okta.PolicyBranchApi(api_client)
    policy_id = 'rst1d7xus97faIAgmti0' # str | `id` of the `ACCESS_POLICY`
    branch_id = 'rsb1d7xus97faIAgmti' # str | `id` of the policy branch
    policy_branch_stage_request = okta.PolicyBranchStageRequest() # PolicyBranchStageRequest |  (optional)

    try:
        # Stage a policy branch
        api_response = api_instance.stage_policy_branch(policy_id, branch_id, policy_branch_stage_request=policy_branch_stage_request)
        print("The response of PolicyBranchApi->stage_policy_branch:\n")
        pprint(api_response)
    except Exception as e:
        print("Exception when calling PolicyBranchApi->stage_policy_branch: %s\n" % e)
```



### Parameters


Name | Type | Description  | Notes
------------- | ------------- | ------------- | -------------
 **policy_id** | **str**| &#x60;id&#x60; of the &#x60;ACCESS_POLICY&#x60; | 
 **branch_id** | **str**| &#x60;id&#x60; of the policy branch | 
 **policy_branch_stage_request** | [**PolicyBranchStageRequest**](PolicyBranchStageRequest.md)|  | [optional] 

### Return type

[**PolicyBranch**](PolicyBranch.md)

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

