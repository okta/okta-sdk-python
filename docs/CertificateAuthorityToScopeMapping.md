# CertificateAuthorityToScopeMapping

A persisted Certificate Authority to scope mapping. Returned as items in the `PUT /device-identity/api/v1/certificate-authority-mappings` response, representing the active mappings resulting from the reconcile.

## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**ca_id** | **str** | The &#x60;id&#x60; of the Trusted Certificate Authority that&#39;s mapped to the scope. | 
**id** | **str** | The unique identifier of the Certificate Authority mapping. | [readonly] 
**scope** | [**CAScope**](CAScope.md) |  | 

## Example

```python
from okta.models.certificate_authority_to_scope_mapping import CertificateAuthorityToScopeMapping

# TODO update the JSON string below
json = "{}"
# create an instance of CertificateAuthorityToScopeMapping from a JSON string
certificate_authority_to_scope_mapping_instance = CertificateAuthorityToScopeMapping.from_json(json)
# print the JSON string representation of the object
print(CertificateAuthorityToScopeMapping.to_json())

# convert the object into a dict
certificate_authority_to_scope_mapping_dict = certificate_authority_to_scope_mapping_instance.to_dict()
# create an instance of CertificateAuthorityToScopeMapping from a dict
certificate_authority_to_scope_mapping_from_dict = CertificateAuthorityToScopeMapping.from_dict(certificate_authority_to_scope_mapping_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


