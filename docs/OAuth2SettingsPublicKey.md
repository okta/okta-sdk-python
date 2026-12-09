# OAuth2SettingsPublicKey

The public key in JWK format. Returned when the OAuth authentication method is `PRIVATE_KEY_JWT`.

## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**kty** | **str** | Key type (e.g., &#x60;RSA&#x60;, &#x60;EC&#x60;) | [optional] 
**kid** | **str** | Key ID | [optional] 
**e** | **str** | RSA public exponent | [optional] 
**n** | **str** | RSA modulus | [optional] 

## Example

```python
from okta.models.o_auth2_settings_public_key import OAuth2SettingsPublicKey

# TODO update the JSON string below
json = "{}"
# create an instance of OAuth2SettingsPublicKey from a JSON string
o_auth2_settings_public_key_instance = OAuth2SettingsPublicKey.from_json(json)
# print the JSON string representation of the object
print(OAuth2SettingsPublicKey.to_json())

# convert the object into a dict
o_auth2_settings_public_key_dict = o_auth2_settings_public_key_instance.to_dict()
# create an instance of OAuth2SettingsPublicKey from a dict
o_auth2_settings_public_key_from_dict = OAuth2SettingsPublicKey.from_dict(o_auth2_settings_public_key_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


