# GroupQueryRequest


## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**attributes** | **List[str]** | An array of LDAP group attribute names to retrieve. Restricted attributes: member, memberOf, * | 

## Example

```python
from okta.models.group_query_request import GroupQueryRequest

# TODO update the JSON string below
json = "{}"
# create an instance of GroupQueryRequest from a JSON string
group_query_request_instance = GroupQueryRequest.from_json(json)
# print the JSON string representation of the object
print(GroupQueryRequest.to_json())

# convert the object into a dict
group_query_request_dict = group_query_request_instance.to_dict()
# create an instance of GroupQueryRequest from a dict
group_query_request_from_dict = GroupQueryRequest.from_dict(group_query_request_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


