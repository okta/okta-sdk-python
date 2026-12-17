# CimdClientEntityBindingRequest

Request body for creating a CIMD client entity binding

## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**bound_entity_id** | **str** | Unique identifier of the entity to bind to the CIMD client entity | 
**bound_entity_type** | [**CimdBoundEntityType**](CimdBoundEntityType.md) |  | 

## Example

```python
from okta.models.cimd_client_entity_binding_request import CimdClientEntityBindingRequest

# TODO update the JSON string below
json = "{}"
# create an instance of CimdClientEntityBindingRequest from a JSON string
cimd_client_entity_binding_request_instance = CimdClientEntityBindingRequest.from_json(json)
# print the JSON string representation of the object
print(CimdClientEntityBindingRequest.to_json())

# convert the object into a dict
cimd_client_entity_binding_request_dict = cimd_client_entity_binding_request_instance.to_dict()
# create an instance of CimdClientEntityBindingRequest from a dict
cimd_client_entity_binding_request_from_dict = CimdClientEntityBindingRequest.from_dict(cimd_client_entity_binding_request_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


