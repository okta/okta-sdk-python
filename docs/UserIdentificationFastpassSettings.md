# UserIdentificationFastpassSettings

<x-lifecycle-container><x-lifecycle class=\"oie\"></x-lifecycle></x-lifecycle-container>Specifies the Okta FastPass user identification settings

## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**show_sign_in_button** | **str** | Controls whether to show the Sign in with Okta Verify button on the Sign-In Widget | [optional] 

## Example

```python
from okta.models.user_identification_fastpass_settings import UserIdentificationFastpassSettings

# TODO update the JSON string below
json = "{}"
# create an instance of UserIdentificationFastpassSettings from a JSON string
user_identification_fastpass_settings_instance = UserIdentificationFastpassSettings.from_json(json)
# print the JSON string representation of the object
print(UserIdentificationFastpassSettings.to_json())

# convert the object into a dict
user_identification_fastpass_settings_dict = user_identification_fastpass_settings_instance.to_dict()
# create an instance of UserIdentificationFastpassSettings from a dict
user_identification_fastpass_settings_from_dict = UserIdentificationFastpassSettings.from_dict(user_identification_fastpass_settings_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


