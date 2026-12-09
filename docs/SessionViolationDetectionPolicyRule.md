# SessionViolationDetectionPolicyRule


## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**actions** | [**SessionViolationDetectionPolicyRuleAllOfActions**](SessionViolationDetectionPolicyRuleAllOfActions.md) |  | [optional] 
**conditions** | [**SessionViolationDetectionPolicyRuleAllOfConditions**](SessionViolationDetectionPolicyRuleAllOfConditions.md) |  | [optional] 

## Example

```python
from okta.models.session_violation_detection_policy_rule import SessionViolationDetectionPolicyRule

# TODO update the JSON string below
json = "{}"
# create an instance of SessionViolationDetectionPolicyRule from a JSON string
session_violation_detection_policy_rule_instance = SessionViolationDetectionPolicyRule.from_json(json)
# print the JSON string representation of the object
print(SessionViolationDetectionPolicyRule.to_json())

# convert the object into a dict
session_violation_detection_policy_rule_dict = session_violation_detection_policy_rule_instance.to_dict()
# create an instance of SessionViolationDetectionPolicyRule from a dict
session_violation_detection_policy_rule_from_dict = SessionViolationDetectionPolicyRule.from_dict(session_violation_detection_policy_rule_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


