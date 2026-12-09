# UserIdentificationPolicyRuleConditions

<x-lifecycle-container><x-lifecycle class=\"oie\"></x-lifecycle></x-lifecycle-container>Specifies conditions that must be met for this rule to apply during policy evaluation. The settings specified in the associated rule are applied when the rule conditions are met.

## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**network** | [**PolicyNetworkCondition**](PolicyNetworkCondition.md) |  | [optional] 
**platform** | [**PlatformPolicyRuleCondition**](PlatformPolicyRuleCondition.md) |  | [optional] 

## Example

```python
from okta.models.user_identification_policy_rule_conditions import UserIdentificationPolicyRuleConditions

# TODO update the JSON string below
json = "{}"
# create an instance of UserIdentificationPolicyRuleConditions from a JSON string
user_identification_policy_rule_conditions_instance = UserIdentificationPolicyRuleConditions.from_json(json)
# print the JSON string representation of the object
print(UserIdentificationPolicyRuleConditions.to_json())

# convert the object into a dict
user_identification_policy_rule_conditions_dict = user_identification_policy_rule_conditions_instance.to_dict()
# create an instance of UserIdentificationPolicyRuleConditions from a dict
user_identification_policy_rule_conditions_from_dict = UserIdentificationPolicyRuleConditions.from_dict(user_identification_policy_rule_conditions_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


