# DeviceSignalCollectionPlatformConditionEvaluatorPlatformOperatingSystem


## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**expression** | **str** |  | [optional] 
**type** | [**DeviceSignalCollectionPolicyPlatformOperatingSystemType**](DeviceSignalCollectionPolicyPlatformOperatingSystemType.md) |  | [optional] 
**version** | [**PlatformConditionEvaluatorPlatformOperatingSystemVersion**](PlatformConditionEvaluatorPlatformOperatingSystemVersion.md) |  | [optional] 

## Example

```python
from okta.models.device_signal_collection_platform_condition_evaluator_platform_operating_system import DeviceSignalCollectionPlatformConditionEvaluatorPlatformOperatingSystem

# TODO update the JSON string below
json = "{}"
# create an instance of DeviceSignalCollectionPlatformConditionEvaluatorPlatformOperatingSystem from a JSON string
device_signal_collection_platform_condition_evaluator_platform_operating_system_instance = DeviceSignalCollectionPlatformConditionEvaluatorPlatformOperatingSystem.from_json(json)
# print the JSON string representation of the object
print(DeviceSignalCollectionPlatformConditionEvaluatorPlatformOperatingSystem.to_json())

# convert the object into a dict
device_signal_collection_platform_condition_evaluator_platform_operating_system_dict = device_signal_collection_platform_condition_evaluator_platform_operating_system_instance.to_dict()
# create an instance of DeviceSignalCollectionPlatformConditionEvaluatorPlatformOperatingSystem from a dict
device_signal_collection_platform_condition_evaluator_platform_operating_system_from_dict = DeviceSignalCollectionPlatformConditionEvaluatorPlatformOperatingSystem.from_dict(device_signal_collection_platform_condition_evaluator_platform_operating_system_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


