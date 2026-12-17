# AttackProtectionPolicyRuleConditions

<x-lifecycle-container><x-lifecycle class=\"ea\"></x-lifecycle></x-lifecycle-container>Specifies conditions that must be met during policy evaluation to apply the rule. All policy conditions, and conditions for at least one rule, must be met to apply the settings specified in the policy and the associated rule.

## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**bot_likeliness** | [**AttackProtectionBotLikelinessPolicyRuleCondition**](AttackProtectionBotLikelinessPolicyRuleCondition.md) |  | [optional] 
**flows** | [**AttackProtectionFlowsPolicyRuleCondition**](AttackProtectionFlowsPolicyRuleCondition.md) |  | [optional] 

## Example

```python
from okta.models.attack_protection_policy_rule_conditions import AttackProtectionPolicyRuleConditions

# TODO update the JSON string below
json = "{}"
# create an instance of AttackProtectionPolicyRuleConditions from a JSON string
attack_protection_policy_rule_conditions_instance = AttackProtectionPolicyRuleConditions.from_json(json)
# print the JSON string representation of the object
print(AttackProtectionPolicyRuleConditions.to_json())

# convert the object into a dict
attack_protection_policy_rule_conditions_dict = attack_protection_policy_rule_conditions_instance.to_dict()
# create an instance of AttackProtectionPolicyRuleConditions from a dict
attack_protection_policy_rule_conditions_from_dict = AttackProtectionPolicyRuleConditions.from_dict(attack_protection_policy_rule_conditions_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


