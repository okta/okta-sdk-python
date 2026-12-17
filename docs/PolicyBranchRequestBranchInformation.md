# PolicyBranchRequestBranchInformation

<x-lifecycle-container><x-lifecycle class=\"ea\"></x-lifecycle> <x-lifecycle class=\"oie\"></x-lifecycle></x-lifecycle-container>Branch information supplied when replacing a policy branch

## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**comments** | **str** | Comments or notes about the branch | [optional] 
**id** | **str** | Unique identifier for the policy branch | [optional] 
**settings** | [**PolicyBranchSettings**](PolicyBranchSettings.md) |  | [optional] 
**status** | [**PolicyBranchStatus**](PolicyBranchStatus.md) |  | [optional] 

## Example

```python
from okta.models.policy_branch_request_branch_information import PolicyBranchRequestBranchInformation

# TODO update the JSON string below
json = "{}"
# create an instance of PolicyBranchRequestBranchInformation from a JSON string
policy_branch_request_branch_information_instance = PolicyBranchRequestBranchInformation.from_json(json)
# print the JSON string representation of the object
print(PolicyBranchRequestBranchInformation.to_json())

# convert the object into a dict
policy_branch_request_branch_information_dict = policy_branch_request_branch_information_instance.to_dict()
# create an instance of PolicyBranchRequestBranchInformation from a dict
policy_branch_request_branch_information_from_dict = PolicyBranchRequestBranchInformation.from_dict(policy_branch_request_branch_information_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


