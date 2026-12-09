# CertificateAuthorityList

A collection of certificate authorities

## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**data** | [**List[CertificateAuthority]**](CertificateAuthority.md) | The certificate authorities, roots before intermediates | [optional] 

## Example

```python
from okta.models.certificate_authority_list import CertificateAuthorityList

# TODO update the JSON string below
json = "{}"
# create an instance of CertificateAuthorityList from a JSON string
certificate_authority_list_instance = CertificateAuthorityList.from_json(json)
# print the JSON string representation of the object
print(CertificateAuthorityList.to_json())

# convert the object into a dict
certificate_authority_list_dict = certificate_authority_list_instance.to_dict()
# create an instance of CertificateAuthorityList from a dict
certificate_authority_list_from_dict = CertificateAuthorityList.from_dict(certificate_authority_list_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


