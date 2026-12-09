# PolicyBranchCommentsRequest

<x-lifecycle-container><x-lifecycle class=\"ea\"></x-lifecycle> <x-lifecycle class=\"oie\"></x-lifecycle></x-lifecycle-container>Request object for lifecycle operations that accept comments

## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**comments** | **str** | Comments or notes about the lifecycle operation that the branch is affected by | [optional] 

## Example

```python
from okta.models.policy_branch_comments_request import PolicyBranchCommentsRequest

# TODO update the JSON string below
json = "{}"
# create an instance of PolicyBranchCommentsRequest from a JSON string
policy_branch_comments_request_instance = PolicyBranchCommentsRequest.from_json(json)
# print the JSON string representation of the object
print(PolicyBranchCommentsRequest.to_json())

# convert the object into a dict
policy_branch_comments_request_dict = policy_branch_comments_request_instance.to_dict()
# create an instance of PolicyBranchCommentsRequest from a dict
policy_branch_comments_request_from_dict = PolicyBranchCommentsRequest.from_dict(policy_branch_comments_request_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


