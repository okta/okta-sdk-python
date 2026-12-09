# UserIdentificationPasskeySettings

<x-lifecycle-container><x-lifecycle class=\"oie\"></x-lifecycle></x-lifecycle-container>Specifies the passkey user identification settings

## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**show_sign_in_button** | **str** | Controls whether to show the **Sign in with a passkey** button on the Sign-In Widget.  &gt; **Note:** You can only set &#x60;showSignInButton&#x60; to &#x60;ALWAYS&#x60; when the Passkey (FIDO2 WebAuthn) authenticator is active. | [optional] 

## Example

```python
from okta.models.user_identification_passkey_settings import UserIdentificationPasskeySettings

# TODO update the JSON string below
json = "{}"
# create an instance of UserIdentificationPasskeySettings from a JSON string
user_identification_passkey_settings_instance = UserIdentificationPasskeySettings.from_json(json)
# print the JSON string representation of the object
print(UserIdentificationPasskeySettings.to_json())

# convert the object into a dict
user_identification_passkey_settings_dict = user_identification_passkey_settings_instance.to_dict()
# create an instance of UserIdentificationPasskeySettings from a dict
user_identification_passkey_settings_from_dict = UserIdentificationPasskeySettings.from_dict(user_identification_passkey_settings_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


