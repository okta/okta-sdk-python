# CimdClientEntityLinksMetadataRequirements

Link to the associated CIMD requirement. It's returned when `metadataRequirementsId` contains a value.

## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**href** | **str** |  | [optional] 

## Example

```python
from okta.models.cimd_client_entity_links_metadata_requirements import CimdClientEntityLinksMetadataRequirements

# TODO update the JSON string below
json = "{}"
# create an instance of CimdClientEntityLinksMetadataRequirements from a JSON string
cimd_client_entity_links_metadata_requirements_instance = CimdClientEntityLinksMetadataRequirements.from_json(json)
# print the JSON string representation of the object
print(CimdClientEntityLinksMetadataRequirements.to_json())

# convert the object into a dict
cimd_client_entity_links_metadata_requirements_dict = cimd_client_entity_links_metadata_requirements_instance.to_dict()
# create an instance of CimdClientEntityLinksMetadataRequirements from a dict
cimd_client_entity_links_metadata_requirements_from_dict = CimdClientEntityLinksMetadataRequirements.from_dict(cimd_client_entity_links_metadata_requirements_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


