# XaaCapability

Cross App Access (XAA) capability configuration with supported protocol details.

## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**capability** | **str** | Specifies the XAA capability identifier | 
**supported_protocols** | **List[str]** | Specifies the list of supported XAA protocols | 

## Example

```python
from okta.models.xaa_capability import XaaCapability

# TODO update the JSON string below
json = "{}"
# create an instance of XaaCapability from a JSON string
xaa_capability_instance = XaaCapability.from_json(json)
# print the JSON string representation of the object
print(XaaCapability.to_json())

# convert the object into a dict
xaa_capability_dict = xaa_capability_instance.to_dict()
# create an instance of XaaCapability from a dict
xaa_capability_from_dict = XaaCapability.from_dict(xaa_capability_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


