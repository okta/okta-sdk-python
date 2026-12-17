# AttackProtectionPolicyRule

<x-lifecycle-container><x-lifecycle class=\"ea\"></x-lifecycle></x-lifecycle-container>Specifies a rule in the Attack Protection policy that applies actions to requests matching the authentication flow and bot-likeliness conditions

## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**actions** | [**AttackProtectionPolicyRuleActions**](AttackProtectionPolicyRuleActions.md) |  | [optional] 
**conditions** | [**AttackProtectionPolicyRuleConditions**](AttackProtectionPolicyRuleConditions.md) |  | [optional] 

## Example

```python
from okta.models.attack_protection_policy_rule import AttackProtectionPolicyRule

# TODO update the JSON string below
json = "{}"
# create an instance of AttackProtectionPolicyRule from a JSON string
attack_protection_policy_rule_instance = AttackProtectionPolicyRule.from_json(json)
# print the JSON string representation of the object
print(AttackProtectionPolicyRule.to_json())

# convert the object into a dict
attack_protection_policy_rule_dict = attack_protection_policy_rule_instance.to_dict()
# create an instance of AttackProtectionPolicyRule from a dict
attack_protection_policy_rule_from_dict = AttackProtectionPolicyRule.from_dict(attack_protection_policy_rule_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


