# AppAssignmentTask

An app assignment task

## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**app_instance_id** | **str** | ID of the app instance the task belongs to | 
**assignment_type** | [**ProvisioningTaskAssignmentType**](ProvisioningTaskAssignmentType.md) |  | 
**created_date** | **datetime** | Timestamp when the task was created | [readonly] 
**eligible_actions** | [**List[AppAssignmentTaskAction]**](AppAssignmentTaskAction.md) | Actions that you can currently perform on the task. Empty when none are available, which can also be the case for a &#x60;FAILED&#x60; task. Use this list instead of working out the actions from &#x60;outcome&#x60; or &#x60;reason&#x60;. | 
**error** | **str** | Human-readable error detail from the task. &#x60;null&#x60; when the task has no error text. | 
**id** | **str** | Unique identifier of the task | [readonly] 
**last_updated_date** | **datetime** | Timestamp when the task was last updated | [readonly] 
**outcome** | [**ProvisioningTaskOutcome**](ProvisioningTaskOutcome.md) |  | 
**reason** | [**ProvisioningTaskReason**](ProvisioningTaskReason.md) |  | [optional] 
**user_id** | **str** | ID of the user the task is for | 

## Example

```python
from okta.models.app_assignment_task import AppAssignmentTask

# TODO update the JSON string below
json = "{}"
# create an instance of AppAssignmentTask from a JSON string
app_assignment_task_instance = AppAssignmentTask.from_json(json)
# print the JSON string representation of the object
print(AppAssignmentTask.to_json())

# convert the object into a dict
app_assignment_task_dict = app_assignment_task_instance.to_dict()
# create an instance of AppAssignmentTask from a dict
app_assignment_task_from_dict = AppAssignmentTask.from_dict(app_assignment_task_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


