# AttackProtectionPolicyRuleAttackProtection

<x-lifecycle-container><x-lifecycle class=\"ea\"></x-lifecycle></x-lifecycle-container>The object that contains the `actions` array

## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**actions** | [**List[AttackProtectionPolicyRuleActionsObject]**](AttackProtectionPolicyRuleActionsObject.md) | The actions Okta takes when this rule&#39;s conditions are met. An empty array means Okta takes no further action. Each action can appear only once. You can&#39;t add actions to the catch-all rule. | [optional] 

## Example

```python
from okta.models.attack_protection_policy_rule_attack_protection import AttackProtectionPolicyRuleAttackProtection

# TODO update the JSON string below
json = "{}"
# create an instance of AttackProtectionPolicyRuleAttackProtection from a JSON string
attack_protection_policy_rule_attack_protection_instance = AttackProtectionPolicyRuleAttackProtection.from_json(json)
# print the JSON string representation of the object
print(AttackProtectionPolicyRuleAttackProtection.to_json())

# convert the object into a dict
attack_protection_policy_rule_attack_protection_dict = attack_protection_policy_rule_attack_protection_instance.to_dict()
# create an instance of AttackProtectionPolicyRuleAttackProtection from a dict
attack_protection_policy_rule_attack_protection_from_dict = AttackProtectionPolicyRuleAttackProtection.from_dict(attack_protection_policy_rule_attack_protection_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


