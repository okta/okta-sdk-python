# SamlGroupsInner


## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**name** | **str** | A group attribute name in your SAML app | 

## Example

```python
from okta.models.saml_groups_inner import SamlGroupsInner

# TODO update the JSON string below
json = "{}"
# create an instance of SamlGroupsInner from a JSON string
saml_groups_inner_instance = SamlGroupsInner.from_json(json)
# print the JSON string representation of the object
print(SamlGroupsInner.to_json())

# convert the object into a dict
saml_groups_inner_dict = saml_groups_inner_instance.to_dict()
# create an instance of SamlGroupsInner from a dict
saml_groups_inner_from_dict = SamlGroupsInner.from_dict(saml_groups_inner_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


