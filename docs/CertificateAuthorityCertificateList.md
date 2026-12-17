# CertificateAuthorityCertificateList

A collection of certificate authority certificates

## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**data** | [**List[CertificateAuthorityCertificate]**](CertificateAuthorityCertificate.md) | The certificates, newest first | [optional] 

## Example

```python
from okta.models.certificate_authority_certificate_list import CertificateAuthorityCertificateList

# TODO update the JSON string below
json = "{}"
# create an instance of CertificateAuthorityCertificateList from a JSON string
certificate_authority_certificate_list_instance = CertificateAuthorityCertificateList.from_json(json)
# print the JSON string representation of the object
print(CertificateAuthorityCertificateList.to_json())

# convert the object into a dict
certificate_authority_certificate_list_dict = certificate_authority_certificate_list_instance.to_dict()
# create an instance of CertificateAuthorityCertificateList from a dict
certificate_authority_certificate_list_from_dict = CertificateAuthorityCertificateList.from_dict(certificate_authority_certificate_list_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


