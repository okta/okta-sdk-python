# CertificateAuthorityJsonWebKey

The public key of the certificate, as a JSON Web Key. Only public RSA parameters are returned.

## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**e** | **str** | The RSA public exponent, base64url-encoded | [optional] [readonly] 
**kty** | **str** | The key type. Always &#x60;RSA&#x60;, because Okta generates RSA key pairs for these authorities. | [optional] [readonly] 
**n** | **str** | The RSA modulus, base64url-encoded | [optional] [readonly] 
**use** | **str** | What the key is used for. Always &#x60;sig&#x60;, because a CA key signs certificates. | [optional] [readonly] 

## Example

```python
from okta.models.certificate_authority_json_web_key import CertificateAuthorityJsonWebKey

# TODO update the JSON string below
json = "{}"
# create an instance of CertificateAuthorityJsonWebKey from a JSON string
certificate_authority_json_web_key_instance = CertificateAuthorityJsonWebKey.from_json(json)
# print the JSON string representation of the object
print(CertificateAuthorityJsonWebKey.to_json())

# convert the object into a dict
certificate_authority_json_web_key_dict = certificate_authority_json_web_key_instance.to_dict()
# create an instance of CertificateAuthorityJsonWebKey from a dict
certificate_authority_json_web_key_from_dict = CertificateAuthorityJsonWebKey.from_dict(certificate_authority_json_web_key_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


