# AuthenticatorKeyNfcAllOfProviderConfiguration

The NFC provider type and configuration settings, including PIN requirements and NFC tag type groups

## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**pin_settings** | [**AuthenticatorKeyNfcAllOfProviderConfigurationPinSettings**](AuthenticatorKeyNfcAllOfProviderConfigurationPinSettings.md) |  | 
**authenticator_groups** | [**List[AuthenticatorKeyNfcAllOfProviderConfigurationAuthenticatorGroups]**](AuthenticatorKeyNfcAllOfProviderConfigurationAuthenticatorGroups.md) | Groups that you define to assign a display name to a set of NFC tag type IDs. Tag types include hardware-protected cards, such as MIFARE DESFire, and non-hardware-protected cards, such as NTAG. To retrieve the supported tag type IDs, use the [Proximity Providers API](https://developer.okta.com/docs/api/openapi/okta-management/management/tags/proximityprovider). | 

## Example

```python
from okta.models.authenticator_key_nfc_all_of_provider_configuration import AuthenticatorKeyNfcAllOfProviderConfiguration

# TODO update the JSON string below
json = "{}"
# create an instance of AuthenticatorKeyNfcAllOfProviderConfiguration from a JSON string
authenticator_key_nfc_all_of_provider_configuration_instance = AuthenticatorKeyNfcAllOfProviderConfiguration.from_json(json)
# print the JSON string representation of the object
print(AuthenticatorKeyNfcAllOfProviderConfiguration.to_json())

# convert the object into a dict
authenticator_key_nfc_all_of_provider_configuration_dict = authenticator_key_nfc_all_of_provider_configuration_instance.to_dict()
# create an instance of AuthenticatorKeyNfcAllOfProviderConfiguration from a dict
authenticator_key_nfc_all_of_provider_configuration_from_dict = AuthenticatorKeyNfcAllOfProviderConfiguration.from_dict(authenticator_key_nfc_all_of_provider_configuration_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


