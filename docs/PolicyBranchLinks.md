# PolicyBranchLinks


## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**promote** | [**HrefObject**](HrefObject.md) |  | [optional] 
**rules** | [**HrefObjectRulesLink**](HrefObjectRulesLink.md) |  | [optional] 
**var_self** | [**HrefObjectSelfLink**](HrefObjectSelfLink.md) |  | [optional] 
**stage** | [**HrefObject**](HrefObject.md) |  | [optional] 

## Example

```python
from okta.models.policy_branch_links import PolicyBranchLinks

# TODO update the JSON string below
json = "{}"
# create an instance of PolicyBranchLinks from a JSON string
policy_branch_links_instance = PolicyBranchLinks.from_json(json)
# print the JSON string representation of the object
print(PolicyBranchLinks.to_json())

# convert the object into a dict
policy_branch_links_dict = policy_branch_links_instance.to_dict()
# create an instance of PolicyBranchLinks from a dict
policy_branch_links_from_dict = PolicyBranchLinks.from_dict(policy_branch_links_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


