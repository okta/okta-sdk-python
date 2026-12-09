# DeprovisionTask

A deprovision task

## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**app_instance_id** | **str** | ID of the app instance the task belongs to | 
**created_date** | **datetime** | Timestamp when the task was created | [readonly] 
**eligible_actions** | [**List[ProvisioningTaskAction]**](ProvisioningTaskAction.md) | Actions that you can currently perform on the task. Empty when none are available, which can also be the case for a &#x60;FAILED&#x60; task. Use this list instead of working out the actions from &#x60;outcome&#x60; or &#x60;reason&#x60;. | 
**error** | **str** | Human-readable error detail from the task. &#x60;null&#x60; when the task has no error text. | 
**id** | **str** | Unique identifier of the task | [readonly] 
**last_updated_date** | **datetime** | Timestamp when the task was last updated | [readonly] 
**outcome** | [**ProvisioningTaskOutcome**](ProvisioningTaskOutcome.md) |  | 
**purpose** | [**DeprovisionTaskPurpose**](DeprovisionTaskPurpose.md) |  | 
**reason** | [**ProvisioningTaskReason**](ProvisioningTaskReason.md) |  | [optional] 
**user_id** | **str** | ID of the user the task is for | 

## Example

```python
from okta.models.deprovision_task import DeprovisionTask

# TODO update the JSON string below
json = "{}"
# create an instance of DeprovisionTask from a JSON string
deprovision_task_instance = DeprovisionTask.from_json(json)
# print the JSON string representation of the object
print(DeprovisionTask.to_json())

# convert the object into a dict
deprovision_task_dict = deprovision_task_instance.to_dict()
# create an instance of DeprovisionTask from a dict
deprovision_task_from_dict = DeprovisionTask.from_dict(deprovision_task_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


