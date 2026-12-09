# SessionViolationDetectionPolicyRuleAllOfConditions

Specifies policy evaluation conditions required to apply the rule. All policy conditions and conditions for at least one rule must be met to apply the settings specified in the policy and the associated rule.

## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**network** | [**PolicyNetworkCondition**](PolicyNetworkCondition.md) |  | [optional] 
**risk_score** | [**SessionViolationDetectionRiskScoreCondition**](SessionViolationDetectionRiskScoreCondition.md) |  | [optional] 

## Example

```python
from okta.models.session_violation_detection_policy_rule_all_of_conditions import SessionViolationDetectionPolicyRuleAllOfConditions

# TODO update the JSON string below
json = "{}"
# create an instance of SessionViolationDetectionPolicyRuleAllOfConditions from a JSON string
session_violation_detection_policy_rule_all_of_conditions_instance = SessionViolationDetectionPolicyRuleAllOfConditions.from_json(json)
# print the JSON string representation of the object
print(SessionViolationDetectionPolicyRuleAllOfConditions.to_json())

# convert the object into a dict
session_violation_detection_policy_rule_all_of_conditions_dict = session_violation_detection_policy_rule_all_of_conditions_instance.to_dict()
# create an instance of SessionViolationDetectionPolicyRuleAllOfConditions from a dict
session_violation_detection_policy_rule_all_of_conditions_from_dict = SessionViolationDetectionPolicyRuleAllOfConditions.from_dict(session_violation_detection_policy_rule_all_of_conditions_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


