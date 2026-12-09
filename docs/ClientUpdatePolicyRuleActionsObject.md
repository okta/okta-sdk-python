# ClientUpdatePolicyRuleActionsObject


## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**action** | **str** |  | [optional] 
**value** | **str** |  | [optional] 

## Example

```python
from okta.models.client_update_policy_rule_actions_object import ClientUpdatePolicyRuleActionsObject

# TODO update the JSON string below
json = "{}"
# create an instance of ClientUpdatePolicyRuleActionsObject from a JSON string
client_update_policy_rule_actions_object_instance = ClientUpdatePolicyRuleActionsObject.from_json(json)
# print the JSON string representation of the object
print(ClientUpdatePolicyRuleActionsObject.to_json())

# convert the object into a dict
client_update_policy_rule_actions_object_dict = client_update_policy_rule_actions_object_instance.to_dict()
# create an instance of ClientUpdatePolicyRuleActionsObject from a dict
client_update_policy_rule_actions_object_from_dict = ClientUpdatePolicyRuleActionsObject.from_dict(client_update_policy_rule_actions_object_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


