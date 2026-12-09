# okta.CertificateAuthorityToScopeMappingApi

All URIs are relative to *https://subdomain.okta.com*

Method | HTTP request | Description
------------- | ------------- | -------------
[**list_certificate_authorities_for_scope**](CertificateAuthorityToScopeMappingApi.md#list_certificate_authorities_for_scope) | **GET** /device-identity/api/v1/certificate-authority-mappings/certificate-authorities | List all Certificate Authorities for a scope
[**replace_certificate_authority_mappings**](CertificateAuthorityToScopeMappingApi.md#replace_certificate_authority_mappings) | **PUT** /device-identity/api/v1/certificate-authority-mappings | Replace all Certificate Authority mappings for a scope


# **list_certificate_authorities_for_scope**
> List[CertificateAuthorityToScopeMappingResponse] list_certificate_authorities_for_scope(scope)

List all Certificate Authorities for a scope

Lists all Certificate Authorities (CAs) eligible for the requested scope, annotated with the current mapping for that scope (if any).  Each item represents a CA that's compatible with the requested scope. The `mapping` field is populated when the CA is currently mapped to the scope and is omitted otherwise.

### Example

* Api Key Authentication (apiToken):
* OAuth Authentication (oauth2):

```python
import okta
from okta.models.ca_scope import CAScope
from okta.models.certificate_authority_to_scope_mapping_response import CertificateAuthorityToScopeMappingResponse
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
    api_instance = okta.CertificateAuthorityToScopeMappingApi(api_client)
    scope = okta.CAScope() # CAScope | The Certificate Authority scope. Only Certificate Authorities and mappings for this scope are affected.

    try:
        # List all Certificate Authorities for a scope
        api_response = api_instance.list_certificate_authorities_for_scope(scope)
        print("The response of CertificateAuthorityToScopeMappingApi->list_certificate_authorities_for_scope:\n")
        pprint(api_response)
    except Exception as e:
        print("Exception when calling CertificateAuthorityToScopeMappingApi->list_certificate_authorities_for_scope: %s\n" % e)
```



### Parameters


Name | Type | Description  | Notes
------------- | ------------- | ------------- | -------------
 **scope** | [**CAScope**](.md)| The Certificate Authority scope. Only Certificate Authorities and mappings for this scope are affected. | 

### Return type

[**List[CertificateAuthorityToScopeMappingResponse]**](CertificateAuthorityToScopeMappingResponse.md)

### Authorization

[apiToken](../README.md#apiToken), [oauth2](../README.md#oauth2)

### HTTP request headers

 - **Content-Type**: Not defined
 - **Accept**: application/json

### HTTP response details

| Status code | Description | Response headers |
|-------------|-------------|------------------|
**200** | OK |  -  |
**400** | Bad Request |  -  |
**401** | Unauthorized |  -  |
**403** | Forbidden |  -  |
**429** | Too Many Requests |  -  |

[[Back to top]](#) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to Model list]](../README.md#documentation-for-models) [[Back to README]](../README.md)

# **replace_certificate_authority_mappings**
> List[CertificateAuthorityToScopeMapping] replace_certificate_authority_mappings(scope, mappings)

Replace all Certificate Authority mappings for a scope

Replaces the org's Certificate Authority (CA) mappings for the specified scope with the provided list. Only mappings belonging to the given scope are touched — other scopes are unaffected.  This is a scope-based full reconcile: any existing mappings for the scope that are absent from the request body are deleted, and any CA IDs in the body that aren't already mapped to the scope are inserted. Sending an empty array clears all mappings for the scope without affecting other scopes.  The response contains the resulting active mappings for the scope. Clients that need the full enriched CA view after an update should issue a subsequent `GET /device-identity/api/v1/certificate-authority-mappings/certificate-authorities`.

### Example

* Api Key Authentication (apiToken):
* OAuth Authentication (oauth2):

```python
import okta
from okta.models.ca_scope import CAScope
from okta.models.certificate_authority_to_scope_mapping import CertificateAuthorityToScopeMapping
from okta.models.certificate_authority_to_scope_mapping_request import CertificateAuthorityToScopeMappingRequest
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
    api_instance = okta.CertificateAuthorityToScopeMappingApi(api_client)
    scope = okta.CAScope() # CAScope | The Certificate Authority scope. Only Certificate Authorities and mappings for this scope are affected.
    mappings = [okta.CertificateAuthorityToScopeMappingRequest()] # List[CertificateAuthorityToScopeMappingRequest] | 

    try:
        # Replace all Certificate Authority mappings for a scope
        api_response = api_instance.replace_certificate_authority_mappings(scope, mappings)
        print("The response of CertificateAuthorityToScopeMappingApi->replace_certificate_authority_mappings:\n")
        pprint(api_response)
    except Exception as e:
        print("Exception when calling CertificateAuthorityToScopeMappingApi->replace_certificate_authority_mappings: %s\n" % e)
```



### Parameters


Name | Type | Description  | Notes
------------- | ------------- | ------------- | -------------
 **scope** | [**CAScope**](.md)| The Certificate Authority scope. Only Certificate Authorities and mappings for this scope are affected. | 
 **mappings** | [**List[CertificateAuthorityToScopeMappingRequest]**](CertificateAuthorityToScopeMappingRequest.md)|  | 

### Return type

[**List[CertificateAuthorityToScopeMapping]**](CertificateAuthorityToScopeMapping.md)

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
**401** | Unauthorized |  -  |
**403** | Forbidden |  -  |
**429** | Too Many Requests |  -  |

[[Back to top]](#) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to Model list]](../README.md#documentation-for-models) [[Back to README]](../README.md)

