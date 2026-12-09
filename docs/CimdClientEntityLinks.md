# CimdClientEntityLinks


## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**var_self** | [**CimdClientEntityLinksSelf**](CimdClientEntityLinksSelf.md) |  | [optional] 
**metadata_requirements** | [**CimdClientEntityLinksMetadataRequirements**](CimdClientEntityLinksMetadataRequirements.md) |  | [optional] 
**bindings** | [**List[CimdClientEntityLinksSelf]**](CimdClientEntityLinksSelf.md) | Links to the entities that are bound to the CIMD client entity | [optional] 

## Example

```python
from okta.models.cimd_client_entity_links import CimdClientEntityLinks

# TODO update the JSON string below
json = "{}"
# create an instance of CimdClientEntityLinks from a JSON string
cimd_client_entity_links_instance = CimdClientEntityLinks.from_json(json)
# print the JSON string representation of the object
print(CimdClientEntityLinks.to_json())

# convert the object into a dict
cimd_client_entity_links_dict = cimd_client_entity_links_instance.to_dict()
# create an instance of CimdClientEntityLinks from a dict
cimd_client_entity_links_from_dict = CimdClientEntityLinks.from_dict(cimd_client_entity_links_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


