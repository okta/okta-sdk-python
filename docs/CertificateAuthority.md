# CertificateAuthority

A certificate authority hosted by Okta for your org, identified by its `authorityInstanceId` and stable across renewals

## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**authority_instance_id** | **str** | The stable identifier of the authority. For the authority&#39;s original certificate, this is also that certificate&#39;s &#x60;ski&#x60;, because a CA&#39;s own subject key identifier becomes the authority&#39;s identifier when the CA is created. | [optional] [readonly] 
**ca_type** | [**CertificateAuthorityCaType**](CertificateAuthorityCaType.md) |  | [optional] 
**status** | [**CertificateAuthorityCertificateStatus**](CertificateAuthorityCertificateStatus.md) |  | [optional] 
**subject_dn** | **str** | The distinguished name in the subject of the authority&#39;s certificate | [optional] [readonly] 
**type** | [**CertificateAuthorityType**](CertificateAuthorityType.md) |  | [optional] 
**embedded** | [**CertificateAuthorityEmbedded**](CertificateAuthorityEmbedded.md) |  | [optional] 

## Example

```python
from okta.models.certificate_authority import CertificateAuthority

# TODO update the JSON string below
json = "{}"
# create an instance of CertificateAuthority from a JSON string
certificate_authority_instance = CertificateAuthority.from_json(json)
# print the JSON string representation of the object
print(CertificateAuthority.to_json())

# convert the object into a dict
certificate_authority_dict = certificate_authority_instance.to_dict()
# create an instance of CertificateAuthority from a dict
certificate_authority_from_dict = CertificateAuthority.from_dict(certificate_authority_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


