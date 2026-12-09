# SyncPasswordTask

A sync password task

## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**app_instance_id** | **str** | ID of the app instance the task belongs to | 
**created_date** | **datetime** | Timestamp when the task was created | [readonly] 
**eligible_actions** | [**List[SyncPasswordTaskAction]**](SyncPasswordTaskAction.md) | Actions that you can currently perform on the task. Empty when none are available. Use this list instead of working out the actions from &#x60;outcome&#x60;. | 
**id** | **str** | Unique identifier of the task | [readonly] 
**last_updated_date** | **datetime** | Timestamp when the task was last updated | [readonly] 
**outcome** | [**SyncPasswordTaskOutcome**](SyncPasswordTaskOutcome.md) |  | 
**user_id** | **str** | ID of the user the task is for | 

## Example

```python
from okta.models.sync_password_task import SyncPasswordTask

# TODO update the JSON string below
json = "{}"
# create an instance of SyncPasswordTask from a JSON string
sync_password_task_instance = SyncPasswordTask.from_json(json)
# print the JSON string representation of the object
print(SyncPasswordTask.to_json())

# convert the object into a dict
sync_password_task_dict = sync_password_task_instance.to_dict()
# create an instance of SyncPasswordTask from a dict
sync_password_task_from_dict = SyncPasswordTask.from_dict(sync_password_task_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


