# OfflineFactor

A factor that's enrolled for offline authentication

## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**display_name** | **str** | Human-readable name of the offline factor | [optional] 
**enroll_date** | **datetime** | Timestamp when the offline factor was enrolled | [optional] [readonly] 
**id** | **str** | Unique identifier of the offline factor | [optional] [readonly] 
**profile** | [**OfflineFactorProfile**](OfflineFactorProfile.md) |  | [optional] 
**type** | [**OfflineFactorType**](OfflineFactorType.md) |  | [optional] 

## Example

```python
from okta.models.offline_factor import OfflineFactor

# TODO update the JSON string below
json = "{}"
# create an instance of OfflineFactor from a JSON string
offline_factor_instance = OfflineFactor.from_json(json)
# print the JSON string representation of the object
print(OfflineFactor.to_json())

# convert the object into a dict
offline_factor_dict = offline_factor_instance.to_dict()
# create an instance of OfflineFactor from a dict
offline_factor_from_dict = OfflineFactor.from_dict(offline_factor_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


