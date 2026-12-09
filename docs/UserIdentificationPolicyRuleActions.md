# UserIdentificationPolicyRuleActions

<x-lifecycle-container><x-lifecycle class=\"oie\"></x-lifecycle></x-lifecycle-container>Specifies actions to be taken, or operations that may be allowed, if the rule conditions are satisfied

## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**user_identification** | [**UserIdentificationPolicyRuleIdentification**](UserIdentificationPolicyRuleIdentification.md) |  | [optional] 

## Example

```python
from okta.models.user_identification_policy_rule_actions import UserIdentificationPolicyRuleActions

# TODO update the JSON string below
json = "{}"
# create an instance of UserIdentificationPolicyRuleActions from a JSON string
user_identification_policy_rule_actions_instance = UserIdentificationPolicyRuleActions.from_json(json)
# print the JSON string representation of the object
print(UserIdentificationPolicyRuleActions.to_json())

# convert the object into a dict
user_identification_policy_rule_actions_dict = user_identification_policy_rule_actions_instance.to_dict()
# create an instance of UserIdentificationPolicyRuleActions from a dict
user_identification_policy_rule_actions_from_dict = UserIdentificationPolicyRuleActions.from_dict(user_identification_policy_rule_actions_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


