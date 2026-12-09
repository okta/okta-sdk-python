# StartOrgFailover200Response


## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**results** | [**List[StartOrgFailover200ResponseResultsInner]**](StartOrgFailover200ResponseResultsInner.md) | Results of the failover operation | [optional] 

## Example

```python
from okta.models.start_org_failover200_response import StartOrgFailover200Response

# TODO update the JSON string below
json = "{}"
# create an instance of StartOrgFailover200Response from a JSON string
start_org_failover200_response_instance = StartOrgFailover200Response.from_json(json)
# print the JSON string representation of the object
print(StartOrgFailover200Response.to_json())

# convert the object into a dict
start_org_failover200_response_dict = start_org_failover200_response_instance.to_dict()
# create an instance of StartOrgFailover200Response from a dict
start_org_failover200_response_from_dict = StartOrgFailover200Response.from_dict(start_org_failover200_response_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


