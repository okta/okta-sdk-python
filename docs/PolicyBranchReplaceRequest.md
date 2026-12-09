# PolicyBranchReplaceRequest

<x-lifecycle-container><x-lifecycle class=\"ea\"></x-lifecycle> <x-lifecycle class=\"oie\"></x-lifecycle></x-lifecycle-container>Request object for replacing a policy branch

## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**branch_information** | [**PolicyBranchRequestBranchInformation**](PolicyBranchRequestBranchInformation.md) |  | [optional] 
**description** | **str** | Description of the policy branch | [optional] 
**name** | **str** | Name of the policy branch | 

## Example

```python
from okta.models.policy_branch_replace_request import PolicyBranchReplaceRequest

# TODO update the JSON string below
json = "{}"
# create an instance of PolicyBranchReplaceRequest from a JSON string
policy_branch_replace_request_instance = PolicyBranchReplaceRequest.from_json(json)
# print the JSON string representation of the object
print(PolicyBranchReplaceRequest.to_json())

# convert the object into a dict
policy_branch_replace_request_dict = policy_branch_replace_request_instance.to_dict()
# create an instance of PolicyBranchReplaceRequest from a dict
policy_branch_replace_request_from_dict = PolicyBranchReplaceRequest.from_dict(policy_branch_replace_request_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


