# AppAssignmentTaskAction

Action to perform on an app assignment task. Only the actions listed in a task's `eligibleActions` can be performed on it. If you specify `taskIds` and a task doesn't allow the action, the request is rejected with a `400` error. If you specify `appInstanceIds`, only the tasks that allow the action are acted on. Tasks that no longer allow the action when the request is processed are skipped.

## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------

[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


