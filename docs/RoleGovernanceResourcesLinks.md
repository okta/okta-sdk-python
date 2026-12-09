# RoleGovernanceResourcesLinks


## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**var_self** | [**HrefObjectSelfLink**](HrefObjectSelfLink.md) |  | [optional] 
**next** | [**HrefObjectNextLink**](HrefObjectNextLink.md) |  | [optional] 

## Example

```python
from okta.models.role_governance_resources_links import RoleGovernanceResourcesLinks

# TODO update the JSON string below
json = "{}"
# create an instance of RoleGovernanceResourcesLinks from a JSON string
role_governance_resources_links_instance = RoleGovernanceResourcesLinks.from_json(json)
# print the JSON string representation of the object
print(RoleGovernanceResourcesLinks.to_json())

# convert the object into a dict
role_governance_resources_links_dict = role_governance_resources_links_instance.to_dict()
# create an instance of RoleGovernanceResourcesLinks from a dict
role_governance_resources_links_from_dict = RoleGovernanceResourcesLinks.from_dict(role_governance_resources_links_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


