# ProtectedResource

<x-lifecycle-container><x-lifecycle class=\"oie\"></x-lifecycle></x-lifecycle-container>A resource protected by a custom authorization server. This shape is common to all resource types (see `resourceType`). Type-specific properties, such as `resourceUrl`, are only present for the resource types that have them.

## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**id** | **str** | Unique identifier of the protected resource | [readonly] 
**resource_type** | [**ProtectedResourceType**](ProtectedResourceType.md) |  | 
**resource_url** | **str** | The URL of the protected resource. Present only for resource types that expose a resource URL. | [optional] 
**status** | **str** | Current status of the resource in its lifecycle | [readonly] 
**links** | [**LinksSelf**](LinksSelf.md) |  | 

## Example

```python
from okta.models.protected_resource import ProtectedResource

# TODO update the JSON string below
json = "{}"
# create an instance of ProtectedResource from a JSON string
protected_resource_instance = ProtectedResource.from_json(json)
# print the JSON string representation of the object
print(ProtectedResource.to_json())

# convert the object into a dict
protected_resource_dict = protected_resource_instance.to_dict()
# create an instance of ProtectedResource from a dict
protected_resource_from_dict = ProtectedResource.from_dict(protected_resource_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


