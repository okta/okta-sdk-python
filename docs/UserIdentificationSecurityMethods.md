# UserIdentificationSecurityMethods

<x-lifecycle-container><x-lifecycle class=\"oie\"></x-lifecycle></x-lifecycle-container>Specifies the security methods that can be used to identify the user when signing in

## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**fastpass** | [**UserIdentificationFastpassSettings**](UserIdentificationFastpassSettings.md) |  | [optional] 
**passkey** | [**UserIdentificationPasskeySettings**](UserIdentificationPasskeySettings.md) |  | [optional] 

## Example

```python
from okta.models.user_identification_security_methods import UserIdentificationSecurityMethods

# TODO update the JSON string below
json = "{}"
# create an instance of UserIdentificationSecurityMethods from a JSON string
user_identification_security_methods_instance = UserIdentificationSecurityMethods.from_json(json)
# print the JSON string representation of the object
print(UserIdentificationSecurityMethods.to_json())

# convert the object into a dict
user_identification_security_methods_dict = user_identification_security_methods_instance.to_dict()
# create an instance of UserIdentificationSecurityMethods from a dict
user_identification_security_methods_from_dict = UserIdentificationSecurityMethods.from_dict(user_identification_security_methods_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


