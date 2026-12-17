# StartOrgFailoverRequest


## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**domains** | **List[str]** | The Okta domain to failover | [optional] 

## Example

```python
from okta.models.start_org_failover_request import StartOrgFailoverRequest

# TODO update the JSON string below
json = "{}"
# create an instance of StartOrgFailoverRequest from a JSON string
start_org_failover_request_instance = StartOrgFailoverRequest.from_json(json)
# print the JSON string representation of the object
print(StartOrgFailoverRequest.to_json())

# convert the object into a dict
start_org_failover_request_dict = start_org_failover_request_instance.to_dict()
# create an instance of StartOrgFailoverRequest from a dict
start_org_failover_request_from_dict = StartOrgFailoverRequest.from_dict(start_org_failover_request_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


