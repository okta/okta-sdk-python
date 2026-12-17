# AttackProtectionPolicyRuleActions

<x-lifecycle-container><x-lifecycle class=\"ea\"></x-lifecycle></x-lifecycle-container>Specifies the action to take if the rule conditions are satisfied

## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**attack_protection** | [**AttackProtectionPolicyRuleAttackProtection**](AttackProtectionPolicyRuleAttackProtection.md) |  | [optional] 

## Example

```python
from okta.models.attack_protection_policy_rule_actions import AttackProtectionPolicyRuleActions

# TODO update the JSON string below
json = "{}"
# create an instance of AttackProtectionPolicyRuleActions from a JSON string
attack_protection_policy_rule_actions_instance = AttackProtectionPolicyRuleActions.from_json(json)
# print the JSON string representation of the object
print(AttackProtectionPolicyRuleActions.to_json())

# convert the object into a dict
attack_protection_policy_rule_actions_dict = attack_protection_policy_rule_actions_instance.to_dict()
# create an instance of AttackProtectionPolicyRuleActions from a dict
attack_protection_policy_rule_actions_from_dict = AttackProtectionPolicyRuleActions.from_dict(attack_protection_policy_rule_actions_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


