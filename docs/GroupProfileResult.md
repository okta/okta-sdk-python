# GroupProfileResult


## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**id** | **str** | The ID of the group | [optional] 
**profile** | **Dict[str, object]** | Map of requested attributes and their values | [optional] 

## Example

```python
from okta.models.group_profile_result import GroupProfileResult

# TODO update the JSON string below
json = "{}"
# create an instance of GroupProfileResult from a JSON string
group_profile_result_instance = GroupProfileResult.from_json(json)
# print the JSON string representation of the object
print(GroupProfileResult.to_json())

# convert the object into a dict
group_profile_result_dict = group_profile_result_instance.to_dict()
# create an instance of GroupProfileResult from a dict
group_profile_result_from_dict = GroupProfileResult.from_dict(group_profile_result_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


