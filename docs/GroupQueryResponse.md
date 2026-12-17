# GroupQueryResponse


## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**result_id** | **str** | Identifier used to poll for the query result | [optional] 

## Example

```python
from okta.models.group_query_response import GroupQueryResponse

# TODO update the JSON string below
json = "{}"
# create an instance of GroupQueryResponse from a JSON string
group_query_response_instance = GroupQueryResponse.from_json(json)
# print the JSON string representation of the object
print(GroupQueryResponse.to_json())

# convert the object into a dict
group_query_response_dict = group_query_response_instance.to_dict()
# create an instance of GroupQueryResponse from a dict
group_query_response_from_dict = GroupQueryResponse.from_dict(group_query_response_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


