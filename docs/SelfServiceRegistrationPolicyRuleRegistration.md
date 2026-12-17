# SelfServiceRegistrationPolicyRuleRegistration

<x-lifecycle-container><x-lifecycle class=\"oie\"></x-lifecycle></x-lifecycle-container>Specifies whether to allow or deny the self-service registration attempt

## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**access** | [**PolicyAccess**](PolicyAccess.md) |  | 

## Example

```python
from okta.models.self_service_registration_policy_rule_registration import SelfServiceRegistrationPolicyRuleRegistration

# TODO update the JSON string below
json = "{}"
# create an instance of SelfServiceRegistrationPolicyRuleRegistration from a JSON string
self_service_registration_policy_rule_registration_instance = SelfServiceRegistrationPolicyRuleRegistration.from_json(json)
# print the JSON string representation of the object
print(SelfServiceRegistrationPolicyRuleRegistration.to_json())

# convert the object into a dict
self_service_registration_policy_rule_registration_dict = self_service_registration_policy_rule_registration_instance.to_dict()
# create an instance of SelfServiceRegistrationPolicyRuleRegistration from a dict
self_service_registration_policy_rule_registration_from_dict = SelfServiceRegistrationPolicyRuleRegistration.from_dict(self_service_registration_policy_rule_registration_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


