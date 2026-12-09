# DomainResponse

The properties that define an individual domain.

## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**brand_id** | **str** | The ID number of the brand | [optional] 
**certificate_source_type** | [**DomainCertificateSourceType**](DomainCertificateSourceType.md) |  | [optional] 
**classic_brand_id** | **str** | &lt;x-lifecycle-container&gt;&lt;x-lifecycle class&#x3D;\&quot;ea\&quot;&gt;&lt;/x-lifecycle&gt;&lt;/x-lifecycle-container&gt;The ID of the classic brand associated with this domain. Only present when the &#x60;OIE_CLASSIC_INTEROP&#x60; feature is enabled and the domain is paired with a classic brand. | [optional] 
**dns_records** | [**List[DNSRecordDomains]**](DNSRecordDomains.md) |  | [optional] 
**domain** | **str** | Custom domain name | [optional] 
**id** | **str** | Unique ID of the domain | [optional] 
**public_certificate** | [**DomainCertificateMetadata**](DomainCertificateMetadata.md) |  | [optional] 
**validation_status** | [**DomainValidationStatus**](DomainValidationStatus.md) |  | [optional] 
**links** | [**DomainLinks**](DomainLinks.md) |  | [optional] 

## Example

```python
from okta.models.domain_response import DomainResponse

# TODO update the JSON string below
json = "{}"
# create an instance of DomainResponse from a JSON string
domain_response_instance = DomainResponse.from_json(json)
# print the JSON string representation of the object
print(DomainResponse.to_json())

# convert the object into a dict
domain_response_dict = domain_response_instance.to_dict()
# create an instance of DomainResponse from a dict
domain_response_from_dict = DomainResponse.from_dict(domain_response_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


