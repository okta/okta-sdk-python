# CertificateAuthorityEmbedded

Resources embedded in the authority. Present only when the request sets `expand=certificates`.

## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**certificates** | [**List[CertificateAuthorityCertificate]**](CertificateAuthorityCertificate.md) | Every valid certificate the authority currently holds | [optional] 

## Example

```python
from okta.models.certificate_authority_embedded import CertificateAuthorityEmbedded

# TODO update the JSON string below
json = "{}"
# create an instance of CertificateAuthorityEmbedded from a JSON string
certificate_authority_embedded_instance = CertificateAuthorityEmbedded.from_json(json)
# print the JSON string representation of the object
print(CertificateAuthorityEmbedded.to_json())

# convert the object into a dict
certificate_authority_embedded_dict = certificate_authority_embedded_instance.to_dict()
# create an instance of CertificateAuthorityEmbedded from a dict
certificate_authority_embedded_from_dict = CertificateAuthorityEmbedded.from_dict(certificate_authority_embedded_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


