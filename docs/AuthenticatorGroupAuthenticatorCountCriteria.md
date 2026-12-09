# AuthenticatorGroupAuthenticatorCountCriteria

<x-lifecycle-container><x-lifecycle class=\"ea\"></x-lifecycle></x-lifecycle-container>An enrollment requirement that specifies how many of the group's authenticators that users must enroll

## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**settings** | [**AuthenticatorGroupCriteriaAuthenticatorCountSettings**](AuthenticatorGroupCriteriaAuthenticatorCountSettings.md) |  | 
**type** | **str** |  | 

## Example

```python
from okta.models.authenticator_group_authenticator_count_criteria import AuthenticatorGroupAuthenticatorCountCriteria

# TODO update the JSON string below
json = "{}"
# create an instance of AuthenticatorGroupAuthenticatorCountCriteria from a JSON string
authenticator_group_authenticator_count_criteria_instance = AuthenticatorGroupAuthenticatorCountCriteria.from_json(json)
# print the JSON string representation of the object
print(AuthenticatorGroupAuthenticatorCountCriteria.to_json())

# convert the object into a dict
authenticator_group_authenticator_count_criteria_dict = authenticator_group_authenticator_count_criteria_instance.to_dict()
# create an instance of AuthenticatorGroupAuthenticatorCountCriteria from a dict
authenticator_group_authenticator_count_criteria_from_dict = AuthenticatorGroupAuthenticatorCountCriteria.from_dict(authenticator_group_authenticator_count_criteria_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


