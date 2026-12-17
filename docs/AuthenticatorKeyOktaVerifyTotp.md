# AuthenticatorKeyOktaVerifyTotp


## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**settings** | [**AuthenticatorKeyOktaVerifyFastpassAllOfSettings**](AuthenticatorKeyOktaVerifyFastpassAllOfSettings.md) |  | [optional] 

## Example

```python
from okta.models.authenticator_key_okta_verify_totp import AuthenticatorKeyOktaVerifyTotp

# TODO update the JSON string below
json = "{}"
# create an instance of AuthenticatorKeyOktaVerifyTotp from a JSON string
authenticator_key_okta_verify_totp_instance = AuthenticatorKeyOktaVerifyTotp.from_json(json)
# print the JSON string representation of the object
print(AuthenticatorKeyOktaVerifyTotp.to_json())

# convert the object into a dict
authenticator_key_okta_verify_totp_dict = authenticator_key_okta_verify_totp_instance.to_dict()
# create an instance of AuthenticatorKeyOktaVerifyTotp from a dict
authenticator_key_okta_verify_totp_from_dict = AuthenticatorKeyOktaVerifyTotp.from_dict(authenticator_key_okta_verify_totp_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


