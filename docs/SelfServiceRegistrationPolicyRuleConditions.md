# SelfServiceRegistrationPolicyRuleConditions

<x-lifecycle-container><x-lifecycle class=\"oie\"></x-lifecycle></x-lifecycle-container>Specifies conditions that must be met for this rule to apply. A maximum of 10 rules are supported per policy. A rule matches when all specified conditions are satisfied.

## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**email_domains** | [**SelfServiceRegistrationEmailDomainsCondition**](SelfServiceRegistrationEmailDomainsCondition.md) |  | [optional] 
**network** | [**PolicyNetworkCondition**](PolicyNetworkCondition.md) |  | [optional] 

## Example

```python
from okta.models.self_service_registration_policy_rule_conditions import SelfServiceRegistrationPolicyRuleConditions

# TODO update the JSON string below
json = "{}"
# create an instance of SelfServiceRegistrationPolicyRuleConditions from a JSON string
self_service_registration_policy_rule_conditions_instance = SelfServiceRegistrationPolicyRuleConditions.from_json(json)
# print the JSON string representation of the object
print(SelfServiceRegistrationPolicyRuleConditions.to_json())

# convert the object into a dict
self_service_registration_policy_rule_conditions_dict = self_service_registration_policy_rule_conditions_instance.to_dict()
# create an instance of SelfServiceRegistrationPolicyRuleConditions from a dict
self_service_registration_policy_rule_conditions_from_dict = SelfServiceRegistrationPolicyRuleConditions.from_dict(self_service_registration_policy_rule_conditions_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


