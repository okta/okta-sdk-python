# ClientUpdatePolicyRule


## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**actions** | [**ClientUpdatePolicyRuleAllOfActions**](ClientUpdatePolicyRuleAllOfActions.md) |  | [optional] 
**conditions** | **str** | Rule conditions aren&#39;t supported for this policy type. | [optional] 

## Example

```python
from okta.models.client_update_policy_rule import ClientUpdatePolicyRule

# TODO update the JSON string below
json = "{}"
# create an instance of ClientUpdatePolicyRule from a JSON string
client_update_policy_rule_instance = ClientUpdatePolicyRule.from_json(json)
# print the JSON string representation of the object
print(ClientUpdatePolicyRule.to_json())

# convert the object into a dict
client_update_policy_rule_dict = client_update_policy_rule_instance.to_dict()
# create an instance of ClientUpdatePolicyRule from a dict
client_update_policy_rule_from_dict = ClientUpdatePolicyRule.from_dict(client_update_policy_rule_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


