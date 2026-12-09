# SelectiveRenewalRequest

Which SCEP configurations to migrate onto the renewed certificate, and how. Name at least one configuration, and name each one only once across both lists.

## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**parallel_configs** | [**List[ParallelScepConfig]**](ParallelScepConfig.md) | The configurations to clone against the renewed certificate. Each source configuration stays on the certificate it&#39;s already bound to, so both certificates can enroll devices during the migration. | [optional] 
**rollover_config_ids** | **List[str]** | The IDs of the configurations to move onto the renewed certificate authority. Each keeps its ID and SCEP enrollment URL. | [optional] 

## Example

```python
from okta.models.selective_renewal_request import SelectiveRenewalRequest

# TODO update the JSON string below
json = "{}"
# create an instance of SelectiveRenewalRequest from a JSON string
selective_renewal_request_instance = SelectiveRenewalRequest.from_json(json)
# print the JSON string representation of the object
print(SelectiveRenewalRequest.to_json())

# convert the object into a dict
selective_renewal_request_dict = selective_renewal_request_instance.to_dict()
# create an instance of SelectiveRenewalRequest from a dict
selective_renewal_request_from_dict = SelectiveRenewalRequest.from_dict(selective_renewal_request_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


