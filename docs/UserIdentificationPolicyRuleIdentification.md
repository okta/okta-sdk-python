# UserIdentificationPolicyRuleIdentification

<x-lifecycle-container><x-lifecycle class=\"oie\"></x-lifecycle></x-lifecycle-container>Specifies how user experience is identified when signing in

## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**settings** | [**UserIdentificationSettings**](UserIdentificationSettings.md) |  | [optional] 

## Example

```python
from okta.models.user_identification_policy_rule_identification import UserIdentificationPolicyRuleIdentification

# TODO update the JSON string below
json = "{}"
# create an instance of UserIdentificationPolicyRuleIdentification from a JSON string
user_identification_policy_rule_identification_instance = UserIdentificationPolicyRuleIdentification.from_json(json)
# print the JSON string representation of the object
print(UserIdentificationPolicyRuleIdentification.to_json())

# convert the object into a dict
user_identification_policy_rule_identification_dict = user_identification_policy_rule_identification_instance.to_dict()
# create an instance of UserIdentificationPolicyRuleIdentification from a dict
user_identification_policy_rule_identification_from_dict = UserIdentificationPolicyRuleIdentification.from_dict(user_identification_policy_rule_identification_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


