# ClientUpdatePolicyRuleAllOfActionsUpdateControls

The object that contains the `actions` array

## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**actions** | [**List[ClientUpdatePolicyRuleActionsObject]**](ClientUpdatePolicyRuleActionsObject.md) | The &#x60;updateControls&#x60; object&#39;s &#x60;actions&#x60; array supports one action type that determines if an Okta Verify client version update is allowed. | [optional] 

## Example

```python
from okta.models.client_update_policy_rule_all_of_actions_update_controls import ClientUpdatePolicyRuleAllOfActionsUpdateControls

# TODO update the JSON string below
json = "{}"
# create an instance of ClientUpdatePolicyRuleAllOfActionsUpdateControls from a JSON string
client_update_policy_rule_all_of_actions_update_controls_instance = ClientUpdatePolicyRuleAllOfActionsUpdateControls.from_json(json)
# print the JSON string representation of the object
print(ClientUpdatePolicyRuleAllOfActionsUpdateControls.to_json())

# convert the object into a dict
client_update_policy_rule_all_of_actions_update_controls_dict = client_update_policy_rule_all_of_actions_update_controls_instance.to_dict()
# create an instance of ClientUpdatePolicyRuleAllOfActionsUpdateControls from a dict
client_update_policy_rule_all_of_actions_update_controls_from_dict = ClientUpdatePolicyRuleAllOfActionsUpdateControls.from_dict(client_update_policy_rule_all_of_actions_update_controls_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


