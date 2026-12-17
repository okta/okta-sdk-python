# AppInstanceSearchType

An app integration type and the number of app instances of that type in the org.

## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**count** | **int** | Number of app instances of this type in the org. For admins with scoped app access, the count only includes apps they can view. | 
**type** | [**AppInstanceSearchTypes**](AppInstanceSearchTypes.md) |  | 

## Example

```python
from okta.models.app_instance_search_type import AppInstanceSearchType

# TODO update the JSON string below
json = "{}"
# create an instance of AppInstanceSearchType from a JSON string
app_instance_search_type_instance = AppInstanceSearchType.from_json(json)
# print the JSON string representation of the object
print(AppInstanceSearchType.to_json())

# convert the object into a dict
app_instance_search_type_dict = app_instance_search_type_instance.to_dict()
# create an instance of AppInstanceSearchType from a dict
app_instance_search_type_from_dict = AppInstanceSearchType.from_dict(app_instance_search_type_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


