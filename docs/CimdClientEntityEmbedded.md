# CimdClientEntityEmbedded

Embedded resources that are included when the `expand` query parameter is specified

## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**bindings** | [**List[CimdClientEntityBinding]**](CimdClientEntityBinding.md) | The binding objects attached to the CIMD client entity | [optional] 

## Example

```python
from okta.models.cimd_client_entity_embedded import CimdClientEntityEmbedded

# TODO update the JSON string below
json = "{}"
# create an instance of CimdClientEntityEmbedded from a JSON string
cimd_client_entity_embedded_instance = CimdClientEntityEmbedded.from_json(json)
# print the JSON string representation of the object
print(CimdClientEntityEmbedded.to_json())

# convert the object into a dict
cimd_client_entity_embedded_dict = cimd_client_entity_embedded_instance.to_dict()
# create an instance of CimdClientEntityEmbedded from a dict
cimd_client_entity_embedded_from_dict = CimdClientEntityEmbedded.from_dict(cimd_client_entity_embedded_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


