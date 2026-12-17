# LogBotProtection

<x-lifecycle-container><x-lifecycle class=\"oie\"></x-lifecycle></x-lifecycle-container>The result of the bot protection detection associated with the event

## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**level** | **str** | The bot detected level associated with the bot protection configuration target | [optional] [readonly] 

## Example

```python
from okta.models.log_bot_protection import LogBotProtection

# TODO update the JSON string below
json = "{}"
# create an instance of LogBotProtection from a JSON string
log_bot_protection_instance = LogBotProtection.from_json(json)
# print the JSON string representation of the object
print(LogBotProtection.to_json())

# convert the object into a dict
log_bot_protection_dict = log_bot_protection_instance.to_dict()
# create an instance of LogBotProtection from a dict
log_bot_protection_from_dict = LogBotProtection.from_dict(log_bot_protection_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


