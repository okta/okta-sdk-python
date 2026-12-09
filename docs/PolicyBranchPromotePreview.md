# PolicyBranchPromotePreview

<x-lifecycle-container><x-lifecycle class=\"ea\"></x-lifecycle> <x-lifecycle class=\"oie\"></x-lifecycle></x-lifecycle-container>Preview result for a policy branch promotion

## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**live_branch_modified** | **bool** | Indicates whether the current &#x60;LIVE&#x60; branch has been modified since this branch was created. If it&#39;s &#x60;true&#x60;, promoting this branch results in a conflict. | [optional] [readonly] 

## Example

```python
from okta.models.policy_branch_promote_preview import PolicyBranchPromotePreview

# TODO update the JSON string below
json = "{}"
# create an instance of PolicyBranchPromotePreview from a JSON string
policy_branch_promote_preview_instance = PolicyBranchPromotePreview.from_json(json)
# print the JSON string representation of the object
print(PolicyBranchPromotePreview.to_json())

# convert the object into a dict
policy_branch_promote_preview_dict = policy_branch_promote_preview_instance.to_dict()
# create an instance of PolicyBranchPromotePreview from a dict
policy_branch_promote_preview_from_dict = PolicyBranchPromotePreview.from_dict(policy_branch_promote_preview_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


