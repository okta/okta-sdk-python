# SessionViolationDetectionPolicyEvaluation

<x-lifecycle-container><x-lifecycle class=\"oie\"></x-lifecycle></x-lifecycle-container>Used to control evaluation of the session sign-on policies

## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**enabled** | **bool** | When true, the sign-on policies of the session are evaluated | [optional] 

## Example

```python
from okta.models.session_violation_detection_policy_evaluation import SessionViolationDetectionPolicyEvaluation

# TODO update the JSON string below
json = "{}"
# create an instance of SessionViolationDetectionPolicyEvaluation from a JSON string
session_violation_detection_policy_evaluation_instance = SessionViolationDetectionPolicyEvaluation.from_json(json)
# print the JSON string representation of the object
print(SessionViolationDetectionPolicyEvaluation.to_json())

# convert the object into a dict
session_violation_detection_policy_evaluation_dict = session_violation_detection_policy_evaluation_instance.to_dict()
# create an instance of SessionViolationDetectionPolicyEvaluation from a dict
session_violation_detection_policy_evaluation_from_dict = SessionViolationDetectionPolicyEvaluation.from_dict(session_violation_detection_policy_evaluation_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


