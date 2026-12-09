# IdpDiscoveryPlatformPolicyRuleCondition

Specifies a particular platform or device to match on

## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**exclude** | [**List[IdpDiscoveryPlatformConditionEvaluatorPlatform]**](IdpDiscoveryPlatformConditionEvaluatorPlatform.md) |  | [optional] 
**include** | [**List[IdpDiscoveryPlatformConditionEvaluatorPlatform]**](IdpDiscoveryPlatformConditionEvaluatorPlatform.md) |  | [optional] 

## Example

```python
from okta.models.idp_discovery_platform_policy_rule_condition import IdpDiscoveryPlatformPolicyRuleCondition

# TODO update the JSON string below
json = "{}"
# create an instance of IdpDiscoveryPlatformPolicyRuleCondition from a JSON string
idp_discovery_platform_policy_rule_condition_instance = IdpDiscoveryPlatformPolicyRuleCondition.from_json(json)
# print the JSON string representation of the object
print(IdpDiscoveryPlatformPolicyRuleCondition.to_json())

# convert the object into a dict
idp_discovery_platform_policy_rule_condition_dict = idp_discovery_platform_policy_rule_condition_instance.to_dict()
# create an instance of IdpDiscoveryPlatformPolicyRuleCondition from a dict
idp_discovery_platform_policy_rule_condition_from_dict = IdpDiscoveryPlatformPolicyRuleCondition.from_dict(idp_discovery_platform_policy_rule_condition_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


