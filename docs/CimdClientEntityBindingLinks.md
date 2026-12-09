# CimdClientEntityBindingLinks


## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**var_self** | [**CimdClientEntityLinksSelf**](CimdClientEntityLinksSelf.md) |  | [optional] 
**cimd_client_entity** | [**CimdClientEntityLinksSelf**](CimdClientEntityLinksSelf.md) |  | [optional] 
**bound_entity** | [**CimdClientEntityLinksSelf**](CimdClientEntityLinksSelf.md) |  | [optional] 

## Example

```python
from okta.models.cimd_client_entity_binding_links import CimdClientEntityBindingLinks

# TODO update the JSON string below
json = "{}"
# create an instance of CimdClientEntityBindingLinks from a JSON string
cimd_client_entity_binding_links_instance = CimdClientEntityBindingLinks.from_json(json)
# print the JSON string representation of the object
print(CimdClientEntityBindingLinks.to_json())

# convert the object into a dict
cimd_client_entity_binding_links_dict = cimd_client_entity_binding_links_instance.to_dict()
# create an instance of CimdClientEntityBindingLinks from a dict
cimd_client_entity_binding_links_from_dict = CimdClientEntityBindingLinks.from_dict(cimd_client_entity_binding_links_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


