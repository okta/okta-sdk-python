# UserIdentificationPolicyRule


## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**actions** | [**UserIdentificationPolicyRuleActions**](UserIdentificationPolicyRuleActions.md) |  | [optional] 
**conditions** | [**UserIdentificationPolicyRuleConditions**](UserIdentificationPolicyRuleConditions.md) |  | [optional] 

## Example

```python
from okta.models.user_identification_policy_rule import UserIdentificationPolicyRule

# TODO update the JSON string below
json = "{}"
# create an instance of UserIdentificationPolicyRule from a JSON string
user_identification_policy_rule_instance = UserIdentificationPolicyRule.from_json(json)
# print the JSON string representation of the object
print(UserIdentificationPolicyRule.to_json())

# convert the object into a dict
user_identification_policy_rule_dict = user_identification_policy_rule_instance.to_dict()
# create an instance of UserIdentificationPolicyRule from a dict
user_identification_policy_rule_from_dict = UserIdentificationPolicyRule.from_dict(user_identification_policy_rule_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


