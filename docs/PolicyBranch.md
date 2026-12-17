# PolicyBranch

<x-lifecycle-container><x-lifecycle class=\"ea\"></x-lifecycle> <x-lifecycle class=\"oie\"></x-lifecycle></x-lifecycle-container>Represents a policy branch, which is a policy object that includes branch-specific information

## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**branch_information** | [**PolicyBranchInformation**](PolicyBranchInformation.md) |  | [optional] 
**conditions** | **str** | Policy conditions aren&#39;t supported for &#x60;ACCESS_POLICY&#x60;. Conditions are applied at the rule level. | [optional] 
**created** | **datetime** | Timestamp when the policy branch was created | [optional] [readonly] 
**description** | **str** | Description of the policy | [optional] 
**id** | **str** | Identifier of the policy | [optional] [readonly] 
**last_updated** | **datetime** | Timestamp when the policy branch was last modified | [optional] [readonly] 
**name** | **str** | Name of the policy | 
**priority** | **int** | Specifies the order in which this policy is evaluated in relation to the other policies | [optional] 
**status** | [**LifecycleStatus**](LifecycleStatus.md) |  | [optional] 
**system** | **bool** | Specifies whether Okta created the policy | [optional] [default to False]
**type** | **str** | Policy type. Branching is only supported for &#x60;ACCESS_POLICY&#x60; policies. | 
**embedded** | **Dict[str, object]** |  | [optional] [readonly] 
**links** | [**PolicyBranchLinks**](PolicyBranchLinks.md) |  | [optional] 

## Example

```python
from okta.models.policy_branch import PolicyBranch

# TODO update the JSON string below
json = "{}"
# create an instance of PolicyBranch from a JSON string
policy_branch_instance = PolicyBranch.from_json(json)
# print the JSON string representation of the object
print(PolicyBranch.to_json())

# convert the object into a dict
policy_branch_dict = policy_branch_instance.to_dict()
# create an instance of PolicyBranch from a dict
policy_branch_from_dict = PolicyBranch.from_dict(policy_branch_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


