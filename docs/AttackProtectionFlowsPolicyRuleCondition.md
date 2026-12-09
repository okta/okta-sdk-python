# AttackProtectionFlowsPolicyRuleCondition

<x-lifecycle-container><x-lifecycle class=\"ea\"></x-lifecycle></x-lifecycle-container>Specifies the authentication flows that this rule evaluates. At least one flow is required.

## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**include** | [**List[AttackProtectionSupportedFlow]**](AttackProtectionSupportedFlow.md) | Array of authentication flows that this condition includes | 

## Example

```python
from okta.models.attack_protection_flows_policy_rule_condition import AttackProtectionFlowsPolicyRuleCondition

# TODO update the JSON string below
json = "{}"
# create an instance of AttackProtectionFlowsPolicyRuleCondition from a JSON string
attack_protection_flows_policy_rule_condition_instance = AttackProtectionFlowsPolicyRuleCondition.from_json(json)
# print the JSON string representation of the object
print(AttackProtectionFlowsPolicyRuleCondition.to_json())

# convert the object into a dict
attack_protection_flows_policy_rule_condition_dict = attack_protection_flows_policy_rule_condition_instance.to_dict()
# create an instance of AttackProtectionFlowsPolicyRuleCondition from a dict
attack_protection_flows_policy_rule_condition_from_dict = AttackProtectionFlowsPolicyRuleCondition.from_dict(attack_protection_flows_policy_rule_condition_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


