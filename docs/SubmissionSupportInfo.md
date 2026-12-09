# SubmissionSupportInfo

Submission support details for the org, including support status, submitter persona, and supported capability-protocol pairs

## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**capabilities** | [**List[SubmissionSupportCapabilityInfo]**](SubmissionSupportCapabilityInfo.md) | Capability support details. Empty if submission is not supported. | 
**is_multi_org_deployment_supported** | **bool** | Indicates whether the org can deploy an integration to the managed orgs of an Aerial account. &#x60;true&#x60; only for the &#x60;CUSTOMER&#x60; persona in an Aerial admin org when multi-org deployment is enabled. Always &#x60;false&#x60; for the &#x60;ISV&#x60; persona. | 
**is_submission_supported** | **bool** | Indicates whether app submission is supported for this org | 
**persona** | [**SubmissionPersona**](SubmissionPersona.md) |  | 

## Example

```python
from okta.models.submission_support_info import SubmissionSupportInfo

# TODO update the JSON string below
json = "{}"
# create an instance of SubmissionSupportInfo from a JSON string
submission_support_info_instance = SubmissionSupportInfo.from_json(json)
# print the JSON string representation of the object
print(SubmissionSupportInfo.to_json())

# convert the object into a dict
submission_support_info_dict = submission_support_info_instance.to_dict()
# create an instance of SubmissionSupportInfo from a dict
submission_support_info_from_dict = SubmissionSupportInfo.from_dict(submission_support_info_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


