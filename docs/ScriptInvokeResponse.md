# ScriptInvokeResponse

Response returned when a remote script is successfully invoked.

## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**pid** | **str** | Process ID of the launched process on the agent host | [optional] 
**start_time** | **datetime** | ISO-8601 timestamp of when the process was started | [optional] 

## Example

```python
from okta.models.script_invoke_response import ScriptInvokeResponse

# TODO update the JSON string below
json = "{}"
# create an instance of ScriptInvokeResponse from a JSON string
script_invoke_response_instance = ScriptInvokeResponse.from_json(json)
# print the JSON string representation of the object
print(ScriptInvokeResponse.to_json())

# convert the object into a dict
script_invoke_response_dict = script_invoke_response_instance.to_dict()
# create an instance of ScriptInvokeResponse from a dict
script_invoke_response_from_dict = ScriptInvokeResponse.from_dict(script_invoke_response_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


