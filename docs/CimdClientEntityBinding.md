# CimdClientEntityBinding

Represents a binding between a CIMD client entity and another entity, such as an app instance

## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**bound_entity_id** | **str** | Unique identifier of the entity that&#39;s bound to the CIMD client entity | 
**bound_entity_type** | [**CimdBoundEntityType**](CimdBoundEntityType.md) |  | 
**created** | **datetime** | Timestamp when the binding was created | [optional] [readonly] 
**id** | **str** | Unique identifier for the CIMD client entity binding | [optional] [readonly] 
**last_updated** | **datetime** | Timestamp when the binding was last updated | [optional] [readonly] 
**links** | [**CimdClientEntityBindingLinks**](CimdClientEntityBindingLinks.md) |  | [optional] 

## Example

```python
from okta.models.cimd_client_entity_binding import CimdClientEntityBinding

# TODO update the JSON string below
json = "{}"
# create an instance of CimdClientEntityBinding from a JSON string
cimd_client_entity_binding_instance = CimdClientEntityBinding.from_json(json)
# print the JSON string representation of the object
print(CimdClientEntityBinding.to_json())

# convert the object into a dict
cimd_client_entity_binding_dict = cimd_client_entity_binding_instance.to_dict()
# create an instance of CimdClientEntityBinding from a dict
cimd_client_entity_binding_from_dict = CimdClientEntityBinding.from_dict(cimd_client_entity_binding_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


