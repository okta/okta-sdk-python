# AccessPolicyBranchRuleBranchInformation

Information about the branch this rule belongs to

## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**id** | **str** | Identifier of the branch | [optional] [readonly] 

## Example

```python
from okta.models.access_policy_branch_rule_branch_information import AccessPolicyBranchRuleBranchInformation

# TODO update the JSON string below
json = "{}"
# create an instance of AccessPolicyBranchRuleBranchInformation from a JSON string
access_policy_branch_rule_branch_information_instance = AccessPolicyBranchRuleBranchInformation.from_json(json)
# print the JSON string representation of the object
print(AccessPolicyBranchRuleBranchInformation.to_json())

# convert the object into a dict
access_policy_branch_rule_branch_information_dict = access_policy_branch_rule_branch_information_instance.to_dict()
# create an instance of AccessPolicyBranchRuleBranchInformation from a dict
access_policy_branch_rule_branch_information_from_dict = AccessPolicyBranchRuleBranchInformation.from_dict(access_policy_branch_rule_branch_information_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


