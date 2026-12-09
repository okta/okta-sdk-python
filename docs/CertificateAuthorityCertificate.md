# CertificateAuthorityCertificate

One generation of a certificate authority — a distinct key pair, X.509 certificate, and expiry. Renewal adds a new one to the same authority.

## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**aki** | **str** | The authority key identifier of this certificate — the &#x60;ski&#x60; of the CA certificate that signed it. This is how the trust chain is walked. A self-signed root has no parent. | [optional] [readonly] 
**authority_instance_id** | **str** | The stable identifier of the authority this certificate belongs to | [optional] [readonly] 
**ca_type** | [**CertificateAuthorityCaType**](CertificateAuthorityCaType.md) |  | [optional] 
**created_date** | **datetime** | Timestamp when the object was created | [optional] [readonly] 
**expiration_date** | **datetime** | Timestamp when this certificate expires | [optional] [readonly] 
**jwk** | [**CertificateAuthorityJsonWebKey**](CertificateAuthorityJsonWebKey.md) |  | [optional] 
**last_updated_date** | **datetime** | Timestamp when the object was last updated | [optional] [readonly] 
**rotation_state** | [**CertificateAuthorityRotationState**](CertificateAuthorityRotationState.md) |  | [optional] 
**ski** | **str** | The subject key identifier of this certificate, in uppercase hexadecimal. It identifies the certificate within its authority. | [optional] [readonly] 
**status** | [**CertificateAuthorityCertificateStatus**](CertificateAuthorityCertificateStatus.md) |  | [optional] 
**subject_dn** | **str** | The distinguished name in the subject of this certificate | [optional] [readonly] 
**type** | [**CertificateAuthorityType**](CertificateAuthorityType.md) |  | [optional] 

## Example

```python
from okta.models.certificate_authority_certificate import CertificateAuthorityCertificate

# TODO update the JSON string below
json = "{}"
# create an instance of CertificateAuthorityCertificate from a JSON string
certificate_authority_certificate_instance = CertificateAuthorityCertificate.from_json(json)
# print the JSON string representation of the object
print(CertificateAuthorityCertificate.to_json())

# convert the object into a dict
certificate_authority_certificate_dict = certificate_authority_certificate_instance.to_dict()
# create an instance of CertificateAuthorityCertificate from a dict
certificate_authority_certificate_from_dict = CertificateAuthorityCertificate.from_dict(certificate_authority_certificate_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


