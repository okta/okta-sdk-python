# Xaa

Cross App Access (XAA) settings

## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**requesting_app** | [**XaaRequestingApp**](XaaRequestingApp.md) |  | [optional] 
**resource_app** | [**XaaResourceApp**](XaaResourceApp.md) |  | [optional] 

## Example

```python
from okta.models.xaa import Xaa

# TODO update the JSON string below
json = "{}"
# create an instance of Xaa from a JSON string
xaa_instance = Xaa.from_json(json)
# print the JSON string representation of the object
print(Xaa.to_json())

# convert the object into a dict
xaa_dict = xaa_instance.to_dict()
# create an instance of Xaa from a dict
xaa_from_dict = Xaa.from_dict(xaa_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


