# SessionViolationDetectionPolicy


## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**conditions** | **str** | Policy conditions aren&#39;t supported for this policy type | [optional] 

## Example

```python
from okta.models.session_violation_detection_policy import SessionViolationDetectionPolicy

# TODO update the JSON string below
json = "{}"
# create an instance of SessionViolationDetectionPolicy from a JSON string
session_violation_detection_policy_instance = SessionViolationDetectionPolicy.from_json(json)
# print the JSON string representation of the object
print(SessionViolationDetectionPolicy.to_json())

# convert the object into a dict
session_violation_detection_policy_dict = session_violation_detection_policy_instance.to_dict()
# create an instance of SessionViolationDetectionPolicy from a dict
session_violation_detection_policy_from_dict = SessionViolationDetectionPolicy.from_dict(session_violation_detection_policy_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


