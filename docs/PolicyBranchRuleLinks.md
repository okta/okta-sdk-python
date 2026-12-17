# PolicyBranchRuleLinks


## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**var_self** | [**HrefObjectSelfLink**](HrefObjectSelfLink.md) |  | [optional] 

## Example

```python
from okta.models.policy_branch_rule_links import PolicyBranchRuleLinks

# TODO update the JSON string below
json = "{}"
# create an instance of PolicyBranchRuleLinks from a JSON string
policy_branch_rule_links_instance = PolicyBranchRuleLinks.from_json(json)
# print the JSON string representation of the object
print(PolicyBranchRuleLinks.to_json())

# convert the object into a dict
policy_branch_rule_links_dict = policy_branch_rule_links_instance.to_dict()
# create an instance of PolicyBranchRuleLinks from a dict
policy_branch_rule_links_from_dict = PolicyBranchRuleLinks.from_dict(policy_branch_rule_links_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


