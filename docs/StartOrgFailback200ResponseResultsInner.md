# StartOrgFailback200ResponseResultsInner


## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**domain** | **str** | Domain for your org | [optional] 
**message** | **str** | Domain failback message | [optional] 

## Example

```python
from okta.models.start_org_failback200_response_results_inner import StartOrgFailback200ResponseResultsInner

# TODO update the JSON string below
json = "{}"
# create an instance of StartOrgFailback200ResponseResultsInner from a JSON string
start_org_failback200_response_results_inner_instance = StartOrgFailback200ResponseResultsInner.from_json(json)
# print the JSON string representation of the object
print(StartOrgFailback200ResponseResultsInner.to_json())

# convert the object into a dict
start_org_failback200_response_results_inner_dict = start_org_failback200_response_results_inner_instance.to_dict()
# create an instance of StartOrgFailback200ResponseResultsInner from a dict
start_org_failback200_response_results_inner_from_dict = StartOrgFailback200ResponseResultsInner.from_dict(start_org_failback200_response_results_inner_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


