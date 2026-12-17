# AuthenticatorKeyNfcAllOfProviderConfigurationPinSettings

The PIN configuration configuration setting for the NFC authenticator

## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**length** | **int** | The number of digits that are required for the PIN | 

## Example

```python
from okta.models.authenticator_key_nfc_all_of_provider_configuration_pin_settings import AuthenticatorKeyNfcAllOfProviderConfigurationPinSettings

# TODO update the JSON string below
json = "{}"
# create an instance of AuthenticatorKeyNfcAllOfProviderConfigurationPinSettings from a JSON string
authenticator_key_nfc_all_of_provider_configuration_pin_settings_instance = AuthenticatorKeyNfcAllOfProviderConfigurationPinSettings.from_json(json)
# print the JSON string representation of the object
print(AuthenticatorKeyNfcAllOfProviderConfigurationPinSettings.to_json())

# convert the object into a dict
authenticator_key_nfc_all_of_provider_configuration_pin_settings_dict = authenticator_key_nfc_all_of_provider_configuration_pin_settings_instance.to_dict()
# create an instance of AuthenticatorKeyNfcAllOfProviderConfigurationPinSettings from a dict
authenticator_key_nfc_all_of_provider_configuration_pin_settings_from_dict = AuthenticatorKeyNfcAllOfProviderConfigurationPinSettings.from_dict(authenticator_key_nfc_all_of_provider_configuration_pin_settings_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


