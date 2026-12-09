# SelfServiceRegistrationPolicyRuleActions

<x-lifecycle-container><x-lifecycle class=\"oie\"></x-lifecycle></x-lifecycle-container>Specifies actions to take when the rule conditions are satisfied

## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**registration** | [**SelfServiceRegistrationPolicyRuleRegistration**](SelfServiceRegistrationPolicyRuleRegistration.md) |  | [optional] 

## Example

```python
from okta.models.self_service_registration_policy_rule_actions import SelfServiceRegistrationPolicyRuleActions

# TODO update the JSON string below
json = "{}"
# create an instance of SelfServiceRegistrationPolicyRuleActions from a JSON string
self_service_registration_policy_rule_actions_instance = SelfServiceRegistrationPolicyRuleActions.from_json(json)
# print the JSON string representation of the object
print(SelfServiceRegistrationPolicyRuleActions.to_json())

# convert the object into a dict
self_service_registration_policy_rule_actions_dict = self_service_registration_policy_rule_actions_instance.to_dict()
# create an instance of SelfServiceRegistrationPolicyRuleActions from a dict
self_service_registration_policy_rule_actions_from_dict = SelfServiceRegistrationPolicyRuleActions.from_dict(self_service_registration_policy_rule_actions_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


