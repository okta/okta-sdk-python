# SessionViolationDetectionPolicyRuleAllOfActionsSessionViolationDetection

Used to define the actions taken as a result of evaluating session violation detection policy

## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**policy_evaluation** | [**SessionViolationDetectionPolicyEvaluation**](SessionViolationDetectionPolicyEvaluation.md) |  | [optional] 

## Example

```python
from okta.models.session_violation_detection_policy_rule_all_of_actions_session_violation_detection import SessionViolationDetectionPolicyRuleAllOfActionsSessionViolationDetection

# TODO update the JSON string below
json = "{}"
# create an instance of SessionViolationDetectionPolicyRuleAllOfActionsSessionViolationDetection from a JSON string
session_violation_detection_policy_rule_all_of_actions_session_violation_detection_instance = SessionViolationDetectionPolicyRuleAllOfActionsSessionViolationDetection.from_json(json)
# print the JSON string representation of the object
print(SessionViolationDetectionPolicyRuleAllOfActionsSessionViolationDetection.to_json())

# convert the object into a dict
session_violation_detection_policy_rule_all_of_actions_session_violation_detection_dict = session_violation_detection_policy_rule_all_of_actions_session_violation_detection_instance.to_dict()
# create an instance of SessionViolationDetectionPolicyRuleAllOfActionsSessionViolationDetection from a dict
session_violation_detection_policy_rule_all_of_actions_session_violation_detection_from_dict = SessionViolationDetectionPolicyRuleAllOfActionsSessionViolationDetection.from_dict(session_violation_detection_policy_rule_all_of_actions_session_violation_detection_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


