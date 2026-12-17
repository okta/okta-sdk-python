# IdpDiscoveryPlatformConditionEvaluatorPlatformOperatingSystem


## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**expression** | **str** |  | [optional] 
**type** | [**IdpDiscoveryPolicyPlatformOperatingSystemType**](IdpDiscoveryPolicyPlatformOperatingSystemType.md) |  | [optional] 
**version** | [**PlatformConditionEvaluatorPlatformOperatingSystemVersion**](PlatformConditionEvaluatorPlatformOperatingSystemVersion.md) |  | [optional] 

## Example

```python
from okta.models.idp_discovery_platform_condition_evaluator_platform_operating_system import IdpDiscoveryPlatformConditionEvaluatorPlatformOperatingSystem

# TODO update the JSON string below
json = "{}"
# create an instance of IdpDiscoveryPlatformConditionEvaluatorPlatformOperatingSystem from a JSON string
idp_discovery_platform_condition_evaluator_platform_operating_system_instance = IdpDiscoveryPlatformConditionEvaluatorPlatformOperatingSystem.from_json(json)
# print the JSON string representation of the object
print(IdpDiscoveryPlatformConditionEvaluatorPlatformOperatingSystem.to_json())

# convert the object into a dict
idp_discovery_platform_condition_evaluator_platform_operating_system_dict = idp_discovery_platform_condition_evaluator_platform_operating_system_instance.to_dict()
# create an instance of IdpDiscoveryPlatformConditionEvaluatorPlatformOperatingSystem from a dict
idp_discovery_platform_condition_evaluator_platform_operating_system_from_dict = IdpDiscoveryPlatformConditionEvaluatorPlatformOperatingSystem.from_dict(idp_discovery_platform_condition_evaluator_platform_operating_system_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


