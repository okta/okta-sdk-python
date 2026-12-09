# DeprovisionTaskActionRequest

Specify exactly one of `taskIds` or `appInstanceIds`.

## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**action** | [**ProvisioningTaskAction**](ProvisioningTaskAction.md) |  | 
**app_instance_ids** | **List[str]** | Acts on every currently eligible task across these app instances (maximum 10 by default) | [optional] 
**task_ids** | **List[str]** | Explicit IDs of the tasks to act on (maximum 50 by default) | [optional] 

## Example

```python
from okta.models.deprovision_task_action_request import DeprovisionTaskActionRequest

# TODO update the JSON string below
json = "{}"
# create an instance of DeprovisionTaskActionRequest from a JSON string
deprovision_task_action_request_instance = DeprovisionTaskActionRequest.from_json(json)
# print the JSON string representation of the object
print(DeprovisionTaskActionRequest.to_json())

# convert the object into a dict
deprovision_task_action_request_dict = deprovision_task_action_request_instance.to_dict()
# create an instance of DeprovisionTaskActionRequest from a dict
deprovision_task_action_request_from_dict = DeprovisionTaskActionRequest.from_dict(deprovision_task_action_request_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


