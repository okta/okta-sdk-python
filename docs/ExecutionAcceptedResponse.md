# ExecutionAcceptedResponse


## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**execution_id** | **str** | ID used to retrieve the execution status | 
**status** | [**ExecutionAcceptedResponseStatus**](ExecutionAcceptedResponseStatus.md) |  | 

## Example

```python
from okta.models.execution_accepted_response import ExecutionAcceptedResponse

# TODO update the JSON string below
json = "{}"
# create an instance of ExecutionAcceptedResponse from a JSON string
execution_accepted_response_instance = ExecutionAcceptedResponse.from_json(json)
# print the JSON string representation of the object
print(ExecutionAcceptedResponse.to_json())

# convert the object into a dict
execution_accepted_response_dict = execution_accepted_response_instance.to_dict()
# create an instance of ExecutionAcceptedResponse from a dict
execution_accepted_response_from_dict = ExecutionAcceptedResponse.from_dict(execution_accepted_response_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


