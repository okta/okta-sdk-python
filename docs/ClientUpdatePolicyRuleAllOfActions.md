# ClientUpdatePolicyRuleAllOfActions

The action to take based on the risk event

## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**update_controls** | [**ClientUpdatePolicyRuleAllOfActionsUpdateControls**](ClientUpdatePolicyRuleAllOfActionsUpdateControls.md) |  | [optional] 

## Example

```python
from okta.models.client_update_policy_rule_all_of_actions import ClientUpdatePolicyRuleAllOfActions

# TODO update the JSON string below
json = "{}"
# create an instance of ClientUpdatePolicyRuleAllOfActions from a JSON string
client_update_policy_rule_all_of_actions_instance = ClientUpdatePolicyRuleAllOfActions.from_json(json)
# print the JSON string representation of the object
print(ClientUpdatePolicyRuleAllOfActions.to_json())

# convert the object into a dict
client_update_policy_rule_all_of_actions_dict = client_update_policy_rule_all_of_actions_instance.to_dict()
# create an instance of ClientUpdatePolicyRuleAllOfActions from a dict
client_update_policy_rule_all_of_actions_from_dict = ClientUpdatePolicyRuleAllOfActions.from_dict(client_update_policy_rule_all_of_actions_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


