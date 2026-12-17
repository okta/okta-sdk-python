# okta.CertificateAuthorityApi

All URIs are relative to *https://subdomain.okta.com*

Method | HTTP request | Description
------------- | ------------- | -------------
[**get_certificate_authority**](CertificateAuthorityApi.md#get_certificate_authority) | **GET** /pki/api/v2/certificate-authorities/{authorityInstanceId} | Retrieve a certificate authority
[**get_certificate_authority_certificate**](CertificateAuthorityApi.md#get_certificate_authority_certificate) | **GET** /pki/api/v2/certificate-authorities/{authorityInstanceId}/certificates/{ski} | Retrieve a certificate from a certificate authority
[**get_certificate_authority_certificate_file**](CertificateAuthorityApi.md#get_certificate_authority_certificate_file) | **GET** /pki/api/v2/certificate-authorities/{authorityInstanceId}/certificates/{ski}/download | Retrieve a certificate file from a certificate authority
[**get_registration_authority**](CertificateAuthorityApi.md#get_registration_authority) | **GET** /pki/api/v2/certificate-authorities/{authorityInstanceId}/registration-authorities/{raId} | Retrieve a registration authority
[**list_certificate_authorities**](CertificateAuthorityApi.md#list_certificate_authorities) | **GET** /pki/api/v2/certificate-authorities | List all certificate authorities
[**list_certificate_authority_certificates**](CertificateAuthorityApi.md#list_certificate_authority_certificates) | **GET** /pki/api/v2/certificate-authorities/{authorityInstanceId}/certificates | List all certificates for a certificate authority
[**list_registration_authorities**](CertificateAuthorityApi.md#list_registration_authorities) | **GET** /pki/api/v2/certificate-authorities/{authorityInstanceId}/registration-authorities | List all registration authorities for a certificate authority
[**renew_certificate_authority**](CertificateAuthorityApi.md#renew_certificate_authority) | **POST** /pki/api/v2/certificate-authorities/{authorityInstanceId}/renew | Renew a certificate authority


# **get_certificate_authority**
> CertificateAuthority get_certificate_authority(authority_instance_id, expand=expand)

Retrieve a certificate authority

Retrieves a certificate authority (CA) by its `authorityInstanceId`.  The `authorityInstanceId` is stable across renewals, so this operation addresses the authority as a whole rather than one generation of it. Use `expand=certificates` to include every valid certificate the authority currently holds.

### Example

* Api Key Authentication (apiToken):
* OAuth Authentication (oauth2):

```python
import okta
from okta.models.certificate_authority import CertificateAuthority
from okta.models.certificate_authority_expand import CertificateAuthorityExpand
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
    api_instance = okta.CertificateAuthorityApi(api_client)
    authority_instance_id = 'authority_instance_id_example' # str | The stable identifier of the certificate authority, in uppercase hexadecimal. It survives renewals and is the value embedded in the SCEP enrollment URL.
    expand = okta.CertificateAuthorityExpand() # CertificateAuthorityExpand | Set to `certificates` to include each authority's certificates in `_embedded` (optional)

    try:
        # Retrieve a certificate authority
        api_response = api_instance.get_certificate_authority(authority_instance_id, expand=expand)
        print("The response of CertificateAuthorityApi->get_certificate_authority:\n")
        pprint(api_response)
    except Exception as e:
        print("Exception when calling CertificateAuthorityApi->get_certificate_authority: %s\n" % e)
```



### Parameters


Name | Type | Description  | Notes
------------- | ------------- | ------------- | -------------
 **authority_instance_id** | **str**| The stable identifier of the certificate authority, in uppercase hexadecimal. It survives renewals and is the value embedded in the SCEP enrollment URL. | 
 **expand** | [**CertificateAuthorityExpand**](.md)| Set to &#x60;certificates&#x60; to include each authority&#39;s certificates in &#x60;_embedded&#x60; | [optional] 

### Return type

[**CertificateAuthority**](CertificateAuthority.md)

### Authorization

[apiToken](../README.md#apiToken), [oauth2](../README.md#oauth2)

### HTTP request headers

 - **Content-Type**: Not defined
 - **Accept**: application/json

### HTTP response details

| Status code | Description | Response headers |
|-------------|-------------|------------------|
**200** | OK |  -  |
**401** | Unauthorized |  -  |
**403** | Forbidden |  -  |
**404** | Not Found |  -  |
**429** | Too Many Requests |  -  |

[[Back to top]](#) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to Model list]](../README.md#documentation-for-models) [[Back to README]](../README.md)

# **get_certificate_authority_certificate**
> CertificateAuthorityCertificate get_certificate_authority_certificate(authority_instance_id, ski)

Retrieve a certificate from a certificate authority

Retrieves one certificate from a certificate authority (CA) by its subject key identifier (`ski`).  The request fails with a `404` if the `ski` is unknown, has expired, or belongs to a different authority.

### Example

* Api Key Authentication (apiToken):
* OAuth Authentication (oauth2):

```python
import okta
from okta.models.certificate_authority_certificate import CertificateAuthorityCertificate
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
    api_instance = okta.CertificateAuthorityApi(api_client)
    authority_instance_id = 'authority_instance_id_example' # str | The stable identifier of the certificate authority, in uppercase hexadecimal. It survives renewals and is the value embedded in the SCEP enrollment URL.
    ski = 'ski_example' # str | The subject key identifier of one certificate within the authority, in uppercase hexadecimal

    try:
        # Retrieve a certificate from a certificate authority
        api_response = api_instance.get_certificate_authority_certificate(authority_instance_id, ski)
        print("The response of CertificateAuthorityApi->get_certificate_authority_certificate:\n")
        pprint(api_response)
    except Exception as e:
        print("Exception when calling CertificateAuthorityApi->get_certificate_authority_certificate: %s\n" % e)
```



### Parameters


Name | Type | Description  | Notes
------------- | ------------- | ------------- | -------------
 **authority_instance_id** | **str**| The stable identifier of the certificate authority, in uppercase hexadecimal. It survives renewals and is the value embedded in the SCEP enrollment URL. | 
 **ski** | **str**| The subject key identifier of one certificate within the authority, in uppercase hexadecimal | 

### Return type

[**CertificateAuthorityCertificate**](CertificateAuthorityCertificate.md)

### Authorization

[apiToken](../README.md#apiToken), [oauth2](../README.md#oauth2)

### HTTP request headers

 - **Content-Type**: Not defined
 - **Accept**: application/json

### HTTP response details

| Status code | Description | Response headers |
|-------------|-------------|------------------|
**200** | OK |  -  |
**401** | Unauthorized |  -  |
**403** | Forbidden |  -  |
**404** | Not Found |  -  |
**429** | Too Many Requests |  -  |

[[Back to top]](#) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to Model list]](../README.md#documentation-for-models) [[Back to README]](../README.md)

# **get_certificate_authority_certificate_file**
> bytearray get_certificate_authority_certificate_file(authority_instance_id, ski, format=format, include=include)

Retrieve a certificate file from a certificate authority

Retrieves one certificate authority (CA) certificate as a downloadable file, PEM-encoded by default.  Use `include=chain` to get the certificate concatenated with the CA certificates above it, up to the root. A chain is concatenated PEM, so `include=chain` can't be combined with `format=der`. Asking for the chain of a root CA returns the root certificate on its own, because a self-signed root has no parent.  The response is `application/octet-stream`, and the `Content-Disposition` header names the file: `okta-certificate.pem`, `okta-certificate.der`, or `okta-certificate-chain.pem`.

### Example

* Api Key Authentication (apiToken):
* OAuth Authentication (oauth2):

```python
import okta
from okta.models.certificate_authority_certificate_format import CertificateAuthorityCertificateFormat
from okta.models.certificate_authority_certificate_include import CertificateAuthorityCertificateInclude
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
    api_instance = okta.CertificateAuthorityApi(api_client)
    authority_instance_id = 'authority_instance_id_example' # str | The stable identifier of the certificate authority, in uppercase hexadecimal. It survives renewals and is the value embedded in the SCEP enrollment URL.
    ski = 'ski_example' # str | The subject key identifier of one certificate within the authority, in uppercase hexadecimal
    format = pem # CertificateAuthorityCertificateFormat | The encoding of the downloaded certificate (optional) (default to pem)
    include = okta.CertificateAuthorityCertificateInclude() # CertificateAuthorityCertificateInclude | Set to `chain` to download the certificate together with the CA certificates above it, up to the root. Can't be combined with `format=der`. (optional)

    try:
        # Retrieve a certificate file from a certificate authority
        api_response = api_instance.get_certificate_authority_certificate_file(authority_instance_id, ski, format=format, include=include)
        print("The response of CertificateAuthorityApi->get_certificate_authority_certificate_file:\n")
        pprint(api_response)
    except Exception as e:
        print("Exception when calling CertificateAuthorityApi->get_certificate_authority_certificate_file: %s\n" % e)
```



### Parameters


Name | Type | Description  | Notes
------------- | ------------- | ------------- | -------------
 **authority_instance_id** | **str**| The stable identifier of the certificate authority, in uppercase hexadecimal. It survives renewals and is the value embedded in the SCEP enrollment URL. | 
 **ski** | **str**| The subject key identifier of one certificate within the authority, in uppercase hexadecimal | 
 **format** | [**CertificateAuthorityCertificateFormat**](.md)| The encoding of the downloaded certificate | [optional] [default to pem]
 **include** | [**CertificateAuthorityCertificateInclude**](.md)| Set to &#x60;chain&#x60; to download the certificate together with the CA certificates above it, up to the root. Can&#39;t be combined with &#x60;format&#x3D;der&#x60;. | [optional] 

### Return type

**bytearray**

### Authorization

[apiToken](../README.md#apiToken), [oauth2](../README.md#oauth2)

### HTTP request headers

 - **Content-Type**: Not defined
 - **Accept**: application/octet-stream, application/json

### HTTP response details

| Status code | Description | Response headers |
|-------------|-------------|------------------|
**200** | OK |  * Content-Disposition - Names the downloaded file, for example &#x60;attachment; filename&#x3D;\&quot;okta-certificate.pem\&quot;&#x60; <br>  |
**400** | Bad Request |  -  |
**401** | Unauthorized |  -  |
**403** | Forbidden |  -  |
**404** | Not Found |  -  |
**429** | Too Many Requests |  -  |

[[Back to top]](#) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to Model list]](../README.md#documentation-for-models) [[Back to README]](../README.md)

# **get_registration_authority**
> RegistrationAuthority get_registration_authority(authority_instance_id, ra_id)

Retrieve a registration authority

Retrieves an active registration authority (RA) configuration beneath a certificate authority (CA).  The request fails with a `404` if the `raId` is unknown, if the configuration isn't active, or if it's bound to a certificate outside this authority's lineage.

### Example

* Api Key Authentication (apiToken):
* OAuth Authentication (oauth2):

```python
import okta
from okta.models.registration_authority import RegistrationAuthority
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
    api_instance = okta.CertificateAuthorityApi(api_client)
    authority_instance_id = 'authority_instance_id_example' # str | The stable identifier of the certificate authority, in uppercase hexadecimal. It survives renewals and is the value embedded in the SCEP enrollment URL.
    ra_id = 'ra_id_example' # str | The ID of a registration authority configuration. It's the `raId` segment of the SCEP enrollment URL.

    try:
        # Retrieve a registration authority
        api_response = api_instance.get_registration_authority(authority_instance_id, ra_id)
        print("The response of CertificateAuthorityApi->get_registration_authority:\n")
        pprint(api_response)
    except Exception as e:
        print("Exception when calling CertificateAuthorityApi->get_registration_authority: %s\n" % e)
```



### Parameters


Name | Type | Description  | Notes
------------- | ------------- | ------------- | -------------
 **authority_instance_id** | **str**| The stable identifier of the certificate authority, in uppercase hexadecimal. It survives renewals and is the value embedded in the SCEP enrollment URL. | 
 **ra_id** | **str**| The ID of a registration authority configuration. It&#39;s the &#x60;raId&#x60; segment of the SCEP enrollment URL. | 

### Return type

[**RegistrationAuthority**](RegistrationAuthority.md)

### Authorization

[apiToken](../README.md#apiToken), [oauth2](../README.md#oauth2)

### HTTP request headers

 - **Content-Type**: Not defined
 - **Accept**: application/json

### HTTP response details

| Status code | Description | Response headers |
|-------------|-------------|------------------|
**200** | OK |  -  |
**401** | Unauthorized |  -  |
**403** | Forbidden |  -  |
**404** | Not Found |  -  |
**429** | Too Many Requests |  -  |

[[Back to top]](#) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to Model list]](../README.md#documentation-for-models) [[Back to README]](../README.md)

# **list_certificate_authorities**
> CertificateAuthorityList list_certificate_authorities(type=type, ca_type=ca_type, expand=expand)

List all certificate authorities

Lists all certificate authorities (CAs) in your org.  By default, the response covers both the root and the intermediate CA, and both the Okta CA and the Device Access CA families. Use `type` and `caType` to narrow the result.  Certificates aren't included by default, because an authority holds more than one of them after a renewal. Use `expand=certificates` to get them inline instead of making a second request per authority.

### Example

* Api Key Authentication (apiToken):
* OAuth Authentication (oauth2):

```python
import okta
from okta.models.certificate_authority_ca_type import CertificateAuthorityCaType
from okta.models.certificate_authority_expand import CertificateAuthorityExpand
from okta.models.certificate_authority_list import CertificateAuthorityList
from okta.models.certificate_authority_type import CertificateAuthorityType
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
    api_instance = okta.CertificateAuthorityApi(api_client)
    type = okta.CertificateAuthorityType() # CertificateAuthorityType | Filters the result to root or intermediate certificate authorities. Omit it to get both. (optional)
    ca_type = okta.CertificateAuthorityCaType() # CertificateAuthorityCaType | Filters the result to one certificate authority family. Omit it to get both. (optional)
    expand = okta.CertificateAuthorityExpand() # CertificateAuthorityExpand | Set to `certificates` to include each authority's certificates in `_embedded` (optional)

    try:
        # List all certificate authorities
        api_response = api_instance.list_certificate_authorities(type=type, ca_type=ca_type, expand=expand)
        print("The response of CertificateAuthorityApi->list_certificate_authorities:\n")
        pprint(api_response)
    except Exception as e:
        print("Exception when calling CertificateAuthorityApi->list_certificate_authorities: %s\n" % e)
```



### Parameters


Name | Type | Description  | Notes
------------- | ------------- | ------------- | -------------
 **type** | [**CertificateAuthorityType**](.md)| Filters the result to root or intermediate certificate authorities. Omit it to get both. | [optional] 
 **ca_type** | [**CertificateAuthorityCaType**](.md)| Filters the result to one certificate authority family. Omit it to get both. | [optional] 
 **expand** | [**CertificateAuthorityExpand**](.md)| Set to &#x60;certificates&#x60; to include each authority&#39;s certificates in &#x60;_embedded&#x60; | [optional] 

### Return type

[**CertificateAuthorityList**](CertificateAuthorityList.md)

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

# **list_certificate_authority_certificates**
> CertificateAuthorityCertificateList list_certificate_authority_certificates(authority_instance_id)

List all certificates for a certificate authority

Lists all valid certificates that a certificate authority (CA) currently holds, newest first.  After a renewal, this returns two certificates: the renewed one, with a `rotationState` of `ACTIVE`, and the one it supersedes, with a `rotationState` of `RETIRING`. Expired certificates aren't returned.

### Example

* Api Key Authentication (apiToken):
* OAuth Authentication (oauth2):

```python
import okta
from okta.models.certificate_authority_certificate_list import CertificateAuthorityCertificateList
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
    api_instance = okta.CertificateAuthorityApi(api_client)
    authority_instance_id = 'authority_instance_id_example' # str | The stable identifier of the certificate authority, in uppercase hexadecimal. It survives renewals and is the value embedded in the SCEP enrollment URL.

    try:
        # List all certificates for a certificate authority
        api_response = api_instance.list_certificate_authority_certificates(authority_instance_id)
        print("The response of CertificateAuthorityApi->list_certificate_authority_certificates:\n")
        pprint(api_response)
    except Exception as e:
        print("Exception when calling CertificateAuthorityApi->list_certificate_authority_certificates: %s\n" % e)
```



### Parameters


Name | Type | Description  | Notes
------------- | ------------- | ------------- | -------------
 **authority_instance_id** | **str**| The stable identifier of the certificate authority, in uppercase hexadecimal. It survives renewals and is the value embedded in the SCEP enrollment URL. | 

### Return type

[**CertificateAuthorityCertificateList**](CertificateAuthorityCertificateList.md)

### Authorization

[apiToken](../README.md#apiToken), [oauth2](../README.md#oauth2)

### HTTP request headers

 - **Content-Type**: Not defined
 - **Accept**: application/json

### HTTP response details

| Status code | Description | Response headers |
|-------------|-------------|------------------|
**200** | OK |  -  |
**401** | Unauthorized |  -  |
**403** | Forbidden |  -  |
**404** | Not Found |  -  |
**429** | Too Many Requests |  -  |

[[Back to top]](#) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to Model list]](../README.md#documentation-for-models) [[Back to README]](../README.md)

# **list_registration_authorities**
> RegistrationAuthorityList list_registration_authorities(authority_instance_id)

List all registration authorities for a certificate authority

Lists all active registration authority (RA) configurations beneath a certificate authority (CA). An RA configuration is the SCEP endpoint that your MDM software enrolls devices against.  Listing follows the authority's whole lineage, so during a migration this returns the configurations bound to the expiring CA alongside those bound to the renewed one. A configuration's `aki` identifies the CA certificate it's bound to, and `caExpirationDate` is that certificate's expiry — together they tell you which configurations still need migrating.  Configuration secrets are never returned. For a Microsoft Intune configuration, `configInfo` carries `provider`, `aadClientId`, `aadAuthority`, and `intuneCloudType` but never the client secret.

### Example

* Api Key Authentication (apiToken):
* OAuth Authentication (oauth2):

```python
import okta
from okta.models.registration_authority_list import RegistrationAuthorityList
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
    api_instance = okta.CertificateAuthorityApi(api_client)
    authority_instance_id = 'authority_instance_id_example' # str | The stable identifier of the certificate authority, in uppercase hexadecimal. It survives renewals and is the value embedded in the SCEP enrollment URL.

    try:
        # List all registration authorities for a certificate authority
        api_response = api_instance.list_registration_authorities(authority_instance_id)
        print("The response of CertificateAuthorityApi->list_registration_authorities:\n")
        pprint(api_response)
    except Exception as e:
        print("Exception when calling CertificateAuthorityApi->list_registration_authorities: %s\n" % e)
```



### Parameters


Name | Type | Description  | Notes
------------- | ------------- | ------------- | -------------
 **authority_instance_id** | **str**| The stable identifier of the certificate authority, in uppercase hexadecimal. It survives renewals and is the value embedded in the SCEP enrollment URL. | 

### Return type

[**RegistrationAuthorityList**](RegistrationAuthorityList.md)

### Authorization

[apiToken](../README.md#apiToken), [oauth2](../README.md#oauth2)

### HTTP request headers

 - **Content-Type**: Not defined
 - **Accept**: application/json

### HTTP response details

| Status code | Description | Response headers |
|-------------|-------------|------------------|
**200** | OK |  -  |
**401** | Unauthorized |  -  |
**403** | Forbidden |  -  |
**404** | Not Found |  -  |
**429** | Too Many Requests |  -  |

[[Back to top]](#) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to Model list]](../README.md#documentation-for-models) [[Back to README]](../README.md)

# **renew_certificate_authority**
> SelectiveRenewalResponse renew_certificate_authority(authority_instance_id, selective_renewal_request)

Renew a certificate authority

Renews a certificate authority (CA) by migrating specified Simple Certificate Enrollment Protocol (SCEP) configurations to a pre-generated replacement certificate.  While Okta automatically generates a new CA certificate before your current one expires — valid and able to issue certificates from the moment it's generated — admins must use this operation to complete the renewal by moving their chosen SCEP configurations to the new certificate with one of the following strategies:  * **Rollover.** The configuration moves onto the renewed CA, keeping its ID and SCEP enrollment URL. Choose this when your mobile device management (MDM) software can pick up the renewed CA certificate on its own, as Jamf Pro does. * **Parallel.** The configuration stays on its current certificate, and a new configuration is created against the renewed CA, so both enroll devices while you migrate. Choose this when your MDM software must be given the renewed CA certificate first, as Microsoft Intune does through its trusted certificate profile.  Only a delegated-challenge configuration can be migrated in parallel. Migrate a static or dynamic configuration with `rolloverConfigIds`, which keeps its SCEP enrollment URL anyway.  Name at least one configuration, and call the operation again as each MDM becomes ready. A configuration left behind by an earlier renewal can migrate later.  The request fails with:  * `400` if no configurations are named, a configuration is named twice, or the authority lacks a replacement CA certificate * `404` if a named configuration doesn't exist or `authorityInstanceId` specifies a root CA * `409` if a configuration already migrated (allows safe retries of timed-out requests)  For parallel migrations, a `409` response names the configuration already created from that source. When two requests arrive simultaneously, the second request is refused without a configuration name.

### Example

* Api Key Authentication (apiToken):
* OAuth Authentication (oauth2):

```python
import okta
from okta.models.selective_renewal_request import SelectiveRenewalRequest
from okta.models.selective_renewal_response import SelectiveRenewalResponse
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
    api_instance = okta.CertificateAuthorityApi(api_client)
    authority_instance_id = 'authority_instance_id_example' # str | The stable identifier of the certificate authority, in uppercase hexadecimal. It survives renewals and is the value embedded in the SCEP enrollment URL.
    selective_renewal_request = okta.SelectiveRenewalRequest() # SelectiveRenewalRequest | 

    try:
        # Renew a certificate authority
        api_response = api_instance.renew_certificate_authority(authority_instance_id, selective_renewal_request)
        print("The response of CertificateAuthorityApi->renew_certificate_authority:\n")
        pprint(api_response)
    except Exception as e:
        print("Exception when calling CertificateAuthorityApi->renew_certificate_authority: %s\n" % e)
```



### Parameters


Name | Type | Description  | Notes
------------- | ------------- | ------------- | -------------
 **authority_instance_id** | **str**| The stable identifier of the certificate authority, in uppercase hexadecimal. It survives renewals and is the value embedded in the SCEP enrollment URL. | 
 **selective_renewal_request** | [**SelectiveRenewalRequest**](SelectiveRenewalRequest.md)|  | 

### Return type

[**SelectiveRenewalResponse**](SelectiveRenewalResponse.md)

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
**404** | Not Found |  -  |
**409** | Conflict |  -  |
**429** | Too Many Requests |  -  |

[[Back to top]](#) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to Model list]](../README.md#documentation-for-models) [[Back to README]](../README.md)

