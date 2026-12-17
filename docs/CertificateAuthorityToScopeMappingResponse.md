# CertificateAuthorityToScopeMappingResponse

A Certificate Authority eligible for the requested scope, annotated with its current mapping (if any).

## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**ca_type** | [**CAType**](CAType.md) |  | [optional] 
**created_date** | **datetime** | Timestamp when the object was created | [optional] [readonly] 
**expiration_date** | **datetime** | Timestamp when the object expires | [optional] [readonly] 
**id** | **str** | The &#x60;id&#x60; of the Certificate Authority. | [readonly] 
**issuer_dn** | **str** | The issuer distinguished name parsed from the Certificate Authority&#39;s trust anchor. | [optional] [readonly] 
**last_updated_date** | **datetime** | Timestamp when the object was last updated | [optional] [readonly] 
**mapping** | [**CertificateAuthorityToScopeMappingResponseMapping**](CertificateAuthorityToScopeMappingResponseMapping.md) |  | [optional] 
**status** | [**CertificateStatus**](CertificateStatus.md) |  | [optional] 
**subject_dn** | **str** | The subject distinguished name parsed from the Certificate Authority&#39;s trust anchor. | [optional] [readonly] 

## Example

```python
from okta.models.certificate_authority_to_scope_mapping_response import CertificateAuthorityToScopeMappingResponse

# TODO update the JSON string below
json = "{}"
# create an instance of CertificateAuthorityToScopeMappingResponse from a JSON string
certificate_authority_to_scope_mapping_response_instance = CertificateAuthorityToScopeMappingResponse.from_json(json)
# print the JSON string representation of the object
print(CertificateAuthorityToScopeMappingResponse.to_json())

# convert the object into a dict
certificate_authority_to_scope_mapping_response_dict = certificate_authority_to_scope_mapping_response_instance.to_dict()
# create an instance of CertificateAuthorityToScopeMappingResponse from a dict
certificate_authority_to_scope_mapping_response_from_dict = CertificateAuthorityToScopeMappingResponse.from_dict(certificate_authority_to_scope_mapping_response_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


