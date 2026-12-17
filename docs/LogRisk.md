# LogRisk

Risk associated with the event

## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**detection_name** | **str** | The name of the detection mechanism that identified the risk | [optional] [readonly] 
**issuer** | **str** | The entity that issued the associated risk | [optional] [readonly] 
**level** | **str** | The risk level associated with the request | [optional] [readonly] 
**previous_level** | **str** | The previous risk level (if any) associated with the user | [optional] [readonly] 
**reasons** | **List[str]** | Reasons for the associated risk | [optional] [readonly] 

## Example

```python
from okta.models.log_risk import LogRisk

# TODO update the JSON string below
json = "{}"
# create an instance of LogRisk from a JSON string
log_risk_instance = LogRisk.from_json(json)
# print the JSON string representation of the object
print(LogRisk.to_json())

# convert the object into a dict
log_risk_dict = log_risk_instance.to_dict()
# create an instance of LogRisk from a dict
log_risk_from_dict = LogRisk.from_dict(log_risk_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


