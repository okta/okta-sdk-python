# ScriptInvokeRequest

Request to invoke a remote script on an AD agent.

## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**payload** | **Dict[str, object]** | Optional JSON payload forwarded to the script. Maximum size is 4 KB. | [optional] 
**type** | **str** | The type of script to invoke | 

## Example

```python
from okta.models.script_invoke_request import ScriptInvokeRequest

# TODO update the JSON string below
json = "{}"
# create an instance of ScriptInvokeRequest from a JSON string
script_invoke_request_instance = ScriptInvokeRequest.from_json(json)
# print the JSON string representation of the object
print(ScriptInvokeRequest.to_json())

# convert the object into a dict
script_invoke_request_dict = script_invoke_request_instance.to_dict()
# create an instance of ScriptInvokeRequest from a dict
script_invoke_request_from_dict = ScriptInvokeRequest.from_dict(script_invoke_request_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


