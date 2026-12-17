# CertificateAuthorityToScopeMappingResponseMapping

The Certificate Authority's mapping for the requested scope. Omitted when the Certificate Authority isn't mapped to the requested scope.

## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**id** | **str** | The unique identifier of the Certificate Authority mapping. | [readonly] 
**scope** | [**CAScope**](CAScope.md) |  | 

## Example

```python
from okta.models.certificate_authority_to_scope_mapping_response_mapping import CertificateAuthorityToScopeMappingResponseMapping

# TODO update the JSON string below
json = "{}"
# create an instance of CertificateAuthorityToScopeMappingResponseMapping from a JSON string
certificate_authority_to_scope_mapping_response_mapping_instance = CertificateAuthorityToScopeMappingResponseMapping.from_json(json)
# print the JSON string representation of the object
print(CertificateAuthorityToScopeMappingResponseMapping.to_json())

# convert the object into a dict
certificate_authority_to_scope_mapping_response_mapping_dict = certificate_authority_to_scope_mapping_response_mapping_instance.to_dict()
# create an instance of CertificateAuthorityToScopeMappingResponseMapping from a dict
certificate_authority_to_scope_mapping_response_mapping_from_dict = CertificateAuthorityToScopeMappingResponseMapping.from_dict(certificate_authority_to_scope_mapping_response_mapping_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


