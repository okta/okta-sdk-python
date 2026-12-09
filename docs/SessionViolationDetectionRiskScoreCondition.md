# SessionViolationDetectionRiskScoreCondition

<x-lifecycle-container><x-lifecycle class=\"oie\"></x-lifecycle></x-lifecycle-container>Specifies the minimum risk score level required to trigger the rule

## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**min_risk_level** | **str** | The minimum risk level to match. | 

## Example

```python
from okta.models.session_violation_detection_risk_score_condition import SessionViolationDetectionRiskScoreCondition

# TODO update the JSON string below
json = "{}"
# create an instance of SessionViolationDetectionRiskScoreCondition from a JSON string
session_violation_detection_risk_score_condition_instance = SessionViolationDetectionRiskScoreCondition.from_json(json)
# print the JSON string representation of the object
print(SessionViolationDetectionRiskScoreCondition.to_json())

# convert the object into a dict
session_violation_detection_risk_score_condition_dict = session_violation_detection_risk_score_condition_instance.to_dict()
# create an instance of SessionViolationDetectionRiskScoreCondition from a dict
session_violation_detection_risk_score_condition_from_dict = SessionViolationDetectionRiskScoreCondition.from_dict(session_violation_detection_risk_score_condition_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


