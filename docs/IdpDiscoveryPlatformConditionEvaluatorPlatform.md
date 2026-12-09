# IdpDiscoveryPlatformConditionEvaluatorPlatform


## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**os** | [**IdpDiscoveryPlatformConditionEvaluatorPlatformOperatingSystem**](IdpDiscoveryPlatformConditionEvaluatorPlatformOperatingSystem.md) |  | [optional] 
**type** | [**PolicyPlatformType**](PolicyPlatformType.md) |  | [optional] 

## Example

```python
from okta.models.idp_discovery_platform_condition_evaluator_platform import IdpDiscoveryPlatformConditionEvaluatorPlatform

# TODO update the JSON string below
json = "{}"
# create an instance of IdpDiscoveryPlatformConditionEvaluatorPlatform from a JSON string
idp_discovery_platform_condition_evaluator_platform_instance = IdpDiscoveryPlatformConditionEvaluatorPlatform.from_json(json)
# print the JSON string representation of the object
print(IdpDiscoveryPlatformConditionEvaluatorPlatform.to_json())

# convert the object into a dict
idp_discovery_platform_condition_evaluator_platform_dict = idp_discovery_platform_condition_evaluator_platform_instance.to_dict()
# create an instance of IdpDiscoveryPlatformConditionEvaluatorPlatform from a dict
idp_discovery_platform_condition_evaluator_platform_from_dict = IdpDiscoveryPlatformConditionEvaluatorPlatform.from_dict(idp_discovery_platform_condition_evaluator_platform_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


