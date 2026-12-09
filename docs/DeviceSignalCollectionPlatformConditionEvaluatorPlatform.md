# DeviceSignalCollectionPlatformConditionEvaluatorPlatform


## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**os** | [**DeviceSignalCollectionPlatformConditionEvaluatorPlatformOperatingSystem**](DeviceSignalCollectionPlatformConditionEvaluatorPlatformOperatingSystem.md) |  | [optional] 
**type** | [**DeviceSignalCollectionPolicyPlatformType**](DeviceSignalCollectionPolicyPlatformType.md) |  | [optional] 

## Example

```python
from okta.models.device_signal_collection_platform_condition_evaluator_platform import DeviceSignalCollectionPlatformConditionEvaluatorPlatform

# TODO update the JSON string below
json = "{}"
# create an instance of DeviceSignalCollectionPlatformConditionEvaluatorPlatform from a JSON string
device_signal_collection_platform_condition_evaluator_platform_instance = DeviceSignalCollectionPlatformConditionEvaluatorPlatform.from_json(json)
# print the JSON string representation of the object
print(DeviceSignalCollectionPlatformConditionEvaluatorPlatform.to_json())

# convert the object into a dict
device_signal_collection_platform_condition_evaluator_platform_dict = device_signal_collection_platform_condition_evaluator_platform_instance.to_dict()
# create an instance of DeviceSignalCollectionPlatformConditionEvaluatorPlatform from a dict
device_signal_collection_platform_condition_evaluator_platform_from_dict = DeviceSignalCollectionPlatformConditionEvaluatorPlatform.from_dict(device_signal_collection_platform_condition_evaluator_platform_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


