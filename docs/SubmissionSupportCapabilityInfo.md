# SubmissionSupportCapabilityInfo

Support information for a specific capability

## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**capability** | [**Capability**](Capability.md) |  | 
**is_supported** | **bool** | Indicates whether this capability is supported for the org | 
**protocols** | [**List[SubmissionSupportProtocolInfo]**](SubmissionSupportProtocolInfo.md) | Protocol details for the capability | 

## Example

```python
from okta.models.submission_support_capability_info import SubmissionSupportCapabilityInfo

# TODO update the JSON string below
json = "{}"
# create an instance of SubmissionSupportCapabilityInfo from a JSON string
submission_support_capability_info_instance = SubmissionSupportCapabilityInfo.from_json(json)
# print the JSON string representation of the object
print(SubmissionSupportCapabilityInfo.to_json())

# convert the object into a dict
submission_support_capability_info_dict = submission_support_capability_info_instance.to_dict()
# create an instance of SubmissionSupportCapabilityInfo from a dict
submission_support_capability_info_from_dict = SubmissionSupportCapabilityInfo.from_dict(submission_support_capability_info_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


