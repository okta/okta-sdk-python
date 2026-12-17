# AuthenticatorGroupCriteria

<x-lifecycle-container><x-lifecycle class=\"ea\"></x-lifecycle></x-lifecycle-container>An enrollment requirement for an authenticator group in an authenticator enrollment policy. The `type` property determines the kind of requirement and requirement `settings`. The only available type is `authenticatorCount`, which requires users to enroll a set number of the group's authenticators.

## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**settings** | [**AuthenticatorGroupCriteriaAuthenticatorCountSettings**](AuthenticatorGroupCriteriaAuthenticatorCountSettings.md) |  | 
**type** | **str** |  | 

## Example

```python
from okta.models.authenticator_group_criteria import AuthenticatorGroupCriteria

# TODO update the JSON string below
json = "{}"
# create an instance of AuthenticatorGroupCriteria from a JSON string
authenticator_group_criteria_instance = AuthenticatorGroupCriteria.from_json(json)
# print the JSON string representation of the object
print(AuthenticatorGroupCriteria.to_json())

# convert the object into a dict
authenticator_group_criteria_dict = authenticator_group_criteria_instance.to_dict()
# create an instance of AuthenticatorGroupCriteria from a dict
authenticator_group_criteria_from_dict = AuthenticatorGroupCriteria.from_dict(authenticator_group_criteria_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


