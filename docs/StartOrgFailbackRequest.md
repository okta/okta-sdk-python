# StartOrgFailbackRequest


## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**domains** | **List[str]** | The Okta domain to failback | [optional] 

## Example

```python
from okta.models.start_org_failback_request import StartOrgFailbackRequest

# TODO update the JSON string below
json = "{}"
# create an instance of StartOrgFailbackRequest from a JSON string
start_org_failback_request_instance = StartOrgFailbackRequest.from_json(json)
# print the JSON string representation of the object
print(StartOrgFailbackRequest.to_json())

# convert the object into a dict
start_org_failback_request_dict = start_org_failback_request_instance.to_dict()
# create an instance of StartOrgFailbackRequest from a dict
start_org_failback_request_from_dict = StartOrgFailbackRequest.from_dict(start_org_failback_request_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


