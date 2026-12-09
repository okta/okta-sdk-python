# BotProtectionConfiguration

Bot protection configuration for the org

## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**enforcement_type** | [**BotProtectionEnforcementType**](BotProtectionEnforcementType.md) |  | [optional] 
**level** | [**BotProtectionLevel**](BotProtectionLevel.md) |  | 
**mode** | [**BotProtectionMode**](BotProtectionMode.md) |  | 
**supported_flows** | [**List[BotProtectionSupportedFlow]**](BotProtectionSupportedFlow.md) | An array of authentication flows that have bot protection enabled | [optional] 
**links** | [**LinksSelf**](LinksSelf.md) |  | [optional] 

## Example

```python
from okta.models.bot_protection_configuration import BotProtectionConfiguration

# TODO update the JSON string below
json = "{}"
# create an instance of BotProtectionConfiguration from a JSON string
bot_protection_configuration_instance = BotProtectionConfiguration.from_json(json)
# print the JSON string representation of the object
print(BotProtectionConfiguration.to_json())

# convert the object into a dict
bot_protection_configuration_dict = bot_protection_configuration_instance.to_dict()
# create an instance of BotProtectionConfiguration from a dict
bot_protection_configuration_from_dict = BotProtectionConfiguration.from_dict(bot_protection_configuration_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


