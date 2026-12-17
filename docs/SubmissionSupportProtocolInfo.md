# SubmissionSupportProtocolInfo

Support information for a specific protocol within a capability

## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**is_supported** | **bool** | Indicates whether this protocol is supported in your org.  This property is independent of the &#x60;capabilities.isSupported&#x60; value, which indicates if the capability is supported in the org. An org can support a capability without supporting a specific protocol that the capability uses, and vice versa. However, both the capability and the protocol needs to be supported for the integration to use the protocol with the supported capability.  | 
**protocol** | [**Protocol**](Protocol.md) |  | 
**reasons_not_supported** | [**List[SubmissionSupportProtocolUnsupportedReason]**](SubmissionSupportProtocolUnsupportedReason.md) | Reasons why the protocol is unsupported. Multiple reasons may apply to an unsupported protocol. Omitted when &#x60;isSupported&#x60; is &#x60;true&#x60;. | [optional] 

## Example

```python
from okta.models.submission_support_protocol_info import SubmissionSupportProtocolInfo

# TODO update the JSON string below
json = "{}"
# create an instance of SubmissionSupportProtocolInfo from a JSON string
submission_support_protocol_info_instance = SubmissionSupportProtocolInfo.from_json(json)
# print the JSON string representation of the object
print(SubmissionSupportProtocolInfo.to_json())

# convert the object into a dict
submission_support_protocol_info_dict = submission_support_protocol_info_instance.to_dict()
# create an instance of SubmissionSupportProtocolInfo from a dict
submission_support_protocol_info_from_dict = SubmissionSupportProtocolInfo.from_dict(submission_support_protocol_info_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


