# AttackProtectionBotLikelinessPolicyRuleCondition

<x-lifecycle-container><x-lifecycle class=\"ea\"></x-lifecycle></x-lifecycle-container>Specifies the minimum bot-likeliness confidence level required for this rule to match

## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**min_level** | [**AttackProtectionBotLikelinessLevel**](AttackProtectionBotLikelinessLevel.md) |  | 

## Example

```python
from okta.models.attack_protection_bot_likeliness_policy_rule_condition import AttackProtectionBotLikelinessPolicyRuleCondition

# TODO update the JSON string below
json = "{}"
# create an instance of AttackProtectionBotLikelinessPolicyRuleCondition from a JSON string
attack_protection_bot_likeliness_policy_rule_condition_instance = AttackProtectionBotLikelinessPolicyRuleCondition.from_json(json)
# print the JSON string representation of the object
print(AttackProtectionBotLikelinessPolicyRuleCondition.to_json())

# convert the object into a dict
attack_protection_bot_likeliness_policy_rule_condition_dict = attack_protection_bot_likeliness_policy_rule_condition_instance.to_dict()
# create an instance of AttackProtectionBotLikelinessPolicyRuleCondition from a dict
attack_protection_bot_likeliness_policy_rule_condition_from_dict = AttackProtectionBotLikelinessPolicyRuleCondition.from_dict(attack_protection_bot_likeliness_policy_rule_condition_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


