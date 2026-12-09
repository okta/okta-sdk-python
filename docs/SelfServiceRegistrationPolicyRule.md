# SelfServiceRegistrationPolicyRule


## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**actions** | [**SelfServiceRegistrationPolicyRuleActions**](SelfServiceRegistrationPolicyRuleActions.md) |  | [optional] 
**conditions** | [**SelfServiceRegistrationPolicyRuleConditions**](SelfServiceRegistrationPolicyRuleConditions.md) |  | [optional] 

## Example

```python
from okta.models.self_service_registration_policy_rule import SelfServiceRegistrationPolicyRule

# TODO update the JSON string below
json = "{}"
# create an instance of SelfServiceRegistrationPolicyRule from a JSON string
self_service_registration_policy_rule_instance = SelfServiceRegistrationPolicyRule.from_json(json)
# print the JSON string representation of the object
print(SelfServiceRegistrationPolicyRule.to_json())

# convert the object into a dict
self_service_registration_policy_rule_dict = self_service_registration_policy_rule_instance.to_dict()
# create an instance of SelfServiceRegistrationPolicyRule from a dict
self_service_registration_policy_rule_from_dict = SelfServiceRegistrationPolicyRule.from_dict(self_service_registration_policy_rule_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


