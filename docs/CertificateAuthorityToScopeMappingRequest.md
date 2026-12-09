# CertificateAuthorityToScopeMappingRequest

A request item for the `PUT /device-identity/api/v1/certificate-authority-mappings` body. The scope is specified as a query parameter and applies uniformly to all items in the list.

## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**ca_id** | **str** | The &#x60;id&#x60; of the Trusted Certificate Authority to map to the scope. | 

## Example

```python
from okta.models.certificate_authority_to_scope_mapping_request import CertificateAuthorityToScopeMappingRequest

# TODO update the JSON string below
json = "{}"
# create an instance of CertificateAuthorityToScopeMappingRequest from a JSON string
certificate_authority_to_scope_mapping_request_instance = CertificateAuthorityToScopeMappingRequest.from_json(json)
# print the JSON string representation of the object
print(CertificateAuthorityToScopeMappingRequest.to_json())

# convert the object into a dict
certificate_authority_to_scope_mapping_request_dict = certificate_authority_to_scope_mapping_request_instance.to_dict()
# create an instance of CertificateAuthorityToScopeMappingRequest from a dict
certificate_authority_to_scope_mapping_request_from_dict = CertificateAuthorityToScopeMappingRequest.from_dict(certificate_authority_to_scope_mapping_request_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


