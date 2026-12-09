# UserIdentificationSettings

<x-lifecycle-container><x-lifecycle class=\"oie\"></x-lifecycle></x-lifecycle-container>Specifies the user identification settings available to users when signing in

## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**security_methods** | [**UserIdentificationSecurityMethods**](UserIdentificationSecurityMethods.md) |  | [optional] 

## Example

```python
from okta.models.user_identification_settings import UserIdentificationSettings

# TODO update the JSON string below
json = "{}"
# create an instance of UserIdentificationSettings from a JSON string
user_identification_settings_instance = UserIdentificationSettings.from_json(json)
# print the JSON string representation of the object
print(UserIdentificationSettings.to_json())

# convert the object into a dict
user_identification_settings_dict = user_identification_settings_instance.to_dict()
# create an instance of UserIdentificationSettings from a dict
user_identification_settings_from_dict = UserIdentificationSettings.from_dict(user_identification_settings_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


