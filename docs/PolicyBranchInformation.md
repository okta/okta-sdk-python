# PolicyBranchInformation

<x-lifecycle-container><x-lifecycle class=\"ea\"></x-lifecycle> <x-lifecycle class=\"oie\"></x-lifecycle></x-lifecycle-container>Information about the branch of the policy object, including its `status`

## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**comments** | **str** | Comments or notes about the branch | [optional] 
**id** | **str** | Unique identifier for the policy branch | [optional] [readonly] 
**settings** | [**PolicyBranchSettings**](PolicyBranchSettings.md) |  | [optional] 
**status** | [**PolicyBranchStatus**](PolicyBranchStatus.md) |  | [optional] 

## Example

```python
from okta.models.policy_branch_information import PolicyBranchInformation

# TODO update the JSON string below
json = "{}"
# create an instance of PolicyBranchInformation from a JSON string
policy_branch_information_instance = PolicyBranchInformation.from_json(json)
# print the JSON string representation of the object
print(PolicyBranchInformation.to_json())

# convert the object into a dict
policy_branch_information_dict = policy_branch_information_instance.to_dict()
# create an instance of PolicyBranchInformation from a dict
policy_branch_information_from_dict = PolicyBranchInformation.from_dict(policy_branch_information_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


