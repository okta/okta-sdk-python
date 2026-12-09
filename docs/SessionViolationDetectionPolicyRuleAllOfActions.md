# SessionViolationDetectionPolicyRuleAllOfActions

The action to take when the rule conditions are satisfied

## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**session_violation_detection** | [**SessionViolationDetectionPolicyRuleAllOfActionsSessionViolationDetection**](SessionViolationDetectionPolicyRuleAllOfActionsSessionViolationDetection.md) |  | [optional] 

## Example

```python
from okta.models.session_violation_detection_policy_rule_all_of_actions import SessionViolationDetectionPolicyRuleAllOfActions

# TODO update the JSON string below
json = "{}"
# create an instance of SessionViolationDetectionPolicyRuleAllOfActions from a JSON string
session_violation_detection_policy_rule_all_of_actions_instance = SessionViolationDetectionPolicyRuleAllOfActions.from_json(json)
# print the JSON string representation of the object
print(SessionViolationDetectionPolicyRuleAllOfActions.to_json())

# convert the object into a dict
session_violation_detection_policy_rule_all_of_actions_dict = session_violation_detection_policy_rule_all_of_actions_instance.to_dict()
# create an instance of SessionViolationDetectionPolicyRuleAllOfActions from a dict
session_violation_detection_policy_rule_all_of_actions_from_dict = SessionViolationDetectionPolicyRuleAllOfActions.from_dict(session_violation_detection_policy_rule_all_of_actions_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


