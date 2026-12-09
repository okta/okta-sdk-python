# CredentialVerificationInfo

Credential verification information

## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**completed** | **datetime** | Timestamp that indicates when the latest verification job reached a terminal state (&#x60;COMPLETED&#x60; or &#x60;FAILED&#x60;). Absent while &#x60;verificationState&#x60; is set to &#x60;NOT_INITIALIZED&#x60; or &#x60;IN_PROGRESS&#x60;. | [optional] [readonly] 
**credential_valid** | **bool** | Indicates whether the credentials were verified successfully. &#x60;true&#x60; if the credentials are valid against the downstream application and &#x60;false&#x60; if they are invalid. Present only when &#x60;verificationState&#x60; is &#x60;COMPLETED&#x60;. | [optional] [readonly] 
**error_code** | [**CredentialVerificationErrorCode**](CredentialVerificationErrorCode.md) |  | [optional] 
**error_reason** | **str** | Description of the error | [optional] [readonly] 
**request_id** | **str** | Unique identifier of the most recent verification job initiated for this privileged resource | [optional] [readonly] 
**verification_state** | [**CredentialVerificationState**](CredentialVerificationState.md) |  | [optional] 

## Example

```python
from okta.models.credential_verification_info import CredentialVerificationInfo

# TODO update the JSON string below
json = "{}"
# create an instance of CredentialVerificationInfo from a JSON string
credential_verification_info_instance = CredentialVerificationInfo.from_json(json)
# print the JSON string representation of the object
print(CredentialVerificationInfo.to_json())

# convert the object into a dict
credential_verification_info_dict = credential_verification_info_instance.to_dict()
# create an instance of CredentialVerificationInfo from a dict
credential_verification_info_from_dict = CredentialVerificationInfo.from_dict(credential_verification_info_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


