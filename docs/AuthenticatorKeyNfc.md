# AuthenticatorKeyNfc


## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**provider** | [**AuthenticatorKeyNfcAllOfProvider**](AuthenticatorKeyNfcAllOfProvider.md) |  | [optional] 

## Example

```python
from okta.models.authenticator_key_nfc import AuthenticatorKeyNfc

# TODO update the JSON string below
json = "{}"
# create an instance of AuthenticatorKeyNfc from a JSON string
authenticator_key_nfc_instance = AuthenticatorKeyNfc.from_json(json)
# print the JSON string representation of the object
print(AuthenticatorKeyNfc.to_json())

# convert the object into a dict
authenticator_key_nfc_dict = authenticator_key_nfc_instance.to_dict()
# create an instance of AuthenticatorKeyNfc from a dict
authenticator_key_nfc_from_dict = AuthenticatorKeyNfc.from_dict(authenticator_key_nfc_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


