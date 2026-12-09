# IdvCapability

Identity Verification (IDV) capability configuration with embedded protocol details.

## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**capability** | **str** | IDV capability identifier | 
**supported_protocols** | **List[str]** | List of supported IDV protocols | 

## Example

```python
from okta.models.idv_capability import IdvCapability

# TODO update the JSON string below
json = "{}"
# create an instance of IdvCapability from a JSON string
idv_capability_instance = IdvCapability.from_json(json)
# print the JSON string representation of the object
print(IdvCapability.to_json())

# convert the object into a dict
idv_capability_dict = idv_capability_instance.to_dict()
# create an instance of IdvCapability from a dict
idv_capability_from_dict = IdvCapability.from_dict(idv_capability_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


