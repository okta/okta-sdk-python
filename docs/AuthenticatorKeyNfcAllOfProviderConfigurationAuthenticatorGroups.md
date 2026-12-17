# AuthenticatorKeyNfcAllOfProviderConfigurationAuthenticatorGroups


## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**name** | **str** | Display name of the authenticator group | 
**nfc_type_ids** | **List[str]** | The NFC tag type IDs that are assigned to the authenticator group | 

## Example

```python
from okta.models.authenticator_key_nfc_all_of_provider_configuration_authenticator_groups import AuthenticatorKeyNfcAllOfProviderConfigurationAuthenticatorGroups

# TODO update the JSON string below
json = "{}"
# create an instance of AuthenticatorKeyNfcAllOfProviderConfigurationAuthenticatorGroups from a JSON string
authenticator_key_nfc_all_of_provider_configuration_authenticator_groups_instance = AuthenticatorKeyNfcAllOfProviderConfigurationAuthenticatorGroups.from_json(json)
# print the JSON string representation of the object
print(AuthenticatorKeyNfcAllOfProviderConfigurationAuthenticatorGroups.to_json())

# convert the object into a dict
authenticator_key_nfc_all_of_provider_configuration_authenticator_groups_dict = authenticator_key_nfc_all_of_provider_configuration_authenticator_groups_instance.to_dict()
# create an instance of AuthenticatorKeyNfcAllOfProviderConfigurationAuthenticatorGroups from a dict
authenticator_key_nfc_all_of_provider_configuration_authenticator_groups_from_dict = AuthenticatorKeyNfcAllOfProviderConfigurationAuthenticatorGroups.from_dict(authenticator_key_nfc_all_of_provider_configuration_authenticator_groups_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


