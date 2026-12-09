# AttackProtectionPolicyRuleActionsObject

<x-lifecycle-container><x-lifecycle class=\"ea\"></x-lifecycle></x-lifecycle-container>Specifies an action that Okta takes when the rule conditions are met

## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**action** | [**AttackProtectionRuleActionType**](AttackProtectionRuleActionType.md) |  | 

## Example

```python
from okta.models.attack_protection_policy_rule_actions_object import AttackProtectionPolicyRuleActionsObject

# TODO update the JSON string below
json = "{}"
# create an instance of AttackProtectionPolicyRuleActionsObject from a JSON string
attack_protection_policy_rule_actions_object_instance = AttackProtectionPolicyRuleActionsObject.from_json(json)
# print the JSON string representation of the object
print(AttackProtectionPolicyRuleActionsObject.to_json())

# convert the object into a dict
attack_protection_policy_rule_actions_object_dict = attack_protection_policy_rule_actions_object_instance.to_dict()
# create an instance of AttackProtectionPolicyRuleActionsObject from a dict
attack_protection_policy_rule_actions_object_from_dict = AttackProtectionPolicyRuleActionsObject.from_dict(attack_protection_policy_rule_actions_object_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


