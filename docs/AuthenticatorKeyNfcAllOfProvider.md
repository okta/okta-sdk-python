# AuthenticatorKeyNfcAllOfProvider

Settings for the NFC authenticator

## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**type** | **str** | Proximity provider type of authenticator | [optional] 
**configuration** | [**AuthenticatorKeyNfcAllOfProviderConfiguration**](AuthenticatorKeyNfcAllOfProviderConfiguration.md) |  | [optional] 

## Example

```python
from okta.models.authenticator_key_nfc_all_of_provider import AuthenticatorKeyNfcAllOfProvider

# TODO update the JSON string below
json = "{}"
# create an instance of AuthenticatorKeyNfcAllOfProvider from a JSON string
authenticator_key_nfc_all_of_provider_instance = AuthenticatorKeyNfcAllOfProvider.from_json(json)
# print the JSON string representation of the object
print(AuthenticatorKeyNfcAllOfProvider.to_json())

# convert the object into a dict
authenticator_key_nfc_all_of_provider_dict = authenticator_key_nfc_all_of_provider_instance.to_dict()
# create an instance of AuthenticatorKeyNfcAllOfProvider from a dict
authenticator_key_nfc_all_of_provider_from_dict = AuthenticatorKeyNfcAllOfProvider.from_dict(authenticator_key_nfc_all_of_provider_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


