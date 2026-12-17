# DeviceSignalCollectionPlatformPolicyRuleCondition

Specifies a particular platform or device to match on

## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**exclude** | [**List[DeviceSignalCollectionPlatformConditionEvaluatorPlatform]**](DeviceSignalCollectionPlatformConditionEvaluatorPlatform.md) |  | [optional] 
**include** | [**List[DeviceSignalCollectionPlatformConditionEvaluatorPlatform]**](DeviceSignalCollectionPlatformConditionEvaluatorPlatform.md) |  | [optional] 

## Example

```python
from okta.models.device_signal_collection_platform_policy_rule_condition import DeviceSignalCollectionPlatformPolicyRuleCondition

# TODO update the JSON string below
json = "{}"
# create an instance of DeviceSignalCollectionPlatformPolicyRuleCondition from a JSON string
device_signal_collection_platform_policy_rule_condition_instance = DeviceSignalCollectionPlatformPolicyRuleCondition.from_json(json)
# print the JSON string representation of the object
print(DeviceSignalCollectionPlatformPolicyRuleCondition.to_json())

# convert the object into a dict
device_signal_collection_platform_policy_rule_condition_dict = device_signal_collection_platform_policy_rule_condition_instance.to_dict()
# create an instance of DeviceSignalCollectionPlatformPolicyRuleCondition from a dict
device_signal_collection_platform_policy_rule_condition_from_dict = DeviceSignalCollectionPlatformPolicyRuleCondition.from_dict(device_signal_collection_platform_policy_rule_condition_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


