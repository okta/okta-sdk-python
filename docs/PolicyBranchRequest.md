# PolicyBranchRequest

<x-lifecycle-container><x-lifecycle class=\"ea\"></x-lifecycle> <x-lifecycle class=\"oie\"></x-lifecycle></x-lifecycle-container>Request object for creating a policy branch

## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**description** | **str** | Description of the policy branch | [optional] 
**name** | **str** | Name of the policy branch | 

## Example

```python
from okta.models.policy_branch_request import PolicyBranchRequest

# TODO update the JSON string below
json = "{}"
# create an instance of PolicyBranchRequest from a JSON string
policy_branch_request_instance = PolicyBranchRequest.from_json(json)
# print the JSON string representation of the object
print(PolicyBranchRequest.to_json())

# convert the object into a dict
policy_branch_request_dict = policy_branch_request_instance.to_dict()
# create an instance of PolicyBranchRequest from a dict
policy_branch_request_from_dict = PolicyBranchRequest.from_dict(policy_branch_request_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


