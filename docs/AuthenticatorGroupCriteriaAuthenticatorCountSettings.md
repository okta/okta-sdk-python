# AuthenticatorGroupCriteriaAuthenticatorCountSettings

<x-lifecycle-container><x-lifecycle class=\"ea\"></x-lifecycle></x-lifecycle-container>Settings for the `authenticatorCount` enrollment requirement. The `count` property specifies the required number of authenticators.

## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**count** | **int** | The number of the group&#39;s authenticators that users must enroll before they can finish enrolling. If you set the value as &#x60;0&#x60;, users aren&#39;t required to enroll any of the group&#39;s authenticators, and all of them are optional for enrollment.  An HTTP 400 error is returned if the value of &#x60;count&#x60; is greater than the number of authenticators in the group. | [optional] 

## Example

```python
from okta.models.authenticator_group_criteria_authenticator_count_settings import AuthenticatorGroupCriteriaAuthenticatorCountSettings

# TODO update the JSON string below
json = "{}"
# create an instance of AuthenticatorGroupCriteriaAuthenticatorCountSettings from a JSON string
authenticator_group_criteria_authenticator_count_settings_instance = AuthenticatorGroupCriteriaAuthenticatorCountSettings.from_json(json)
# print the JSON string representation of the object
print(AuthenticatorGroupCriteriaAuthenticatorCountSettings.to_json())

# convert the object into a dict
authenticator_group_criteria_authenticator_count_settings_dict = authenticator_group_criteria_authenticator_count_settings_instance.to_dict()
# create an instance of AuthenticatorGroupCriteriaAuthenticatorCountSettings from a dict
authenticator_group_criteria_authenticator_count_settings_from_dict = AuthenticatorGroupCriteriaAuthenticatorCountSettings.from_dict(authenticator_group_criteria_authenticator_count_settings_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


