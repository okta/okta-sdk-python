# SubmissionCapabilityEnhanced

Enhanced capability structure with embedded protocol configurations for submission GET endpoint

## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**capability** | **str** | Specifies the XAA capability identifier | 
**supported_protocols** | **List[str]** | Specifies the list of supported XAA protocols | 
**actions** | [**List[SubmissionAction]**](SubmissionAction.md) | Configuration for the Actions protocol. This parameter is required when &#x60;supportedProtocols&#x60; is set to &#x60;ACTIONS&#x60;. | [optional] 

## Example

```python
from okta.models.submission_capability_enhanced import SubmissionCapabilityEnhanced

# TODO update the JSON string below
json = "{}"
# create an instance of SubmissionCapabilityEnhanced from a JSON string
submission_capability_enhanced_instance = SubmissionCapabilityEnhanced.from_json(json)
# print the JSON string representation of the object
print(SubmissionCapabilityEnhanced.to_json())

# convert the object into a dict
submission_capability_enhanced_dict = submission_capability_enhanced_instance.to_dict()
# create an instance of SubmissionCapabilityEnhanced from a dict
submission_capability_enhanced_from_dict = SubmissionCapabilityEnhanced.from_dict(submission_capability_enhanced_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


