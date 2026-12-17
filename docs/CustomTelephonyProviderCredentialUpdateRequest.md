# CustomTelephonyProviderCredentialUpdateRequest

Update custom telephony provider credentials

## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**id** | **str** | ID of the custom telephony provider | [optional] 
**provider_auth_token** | **str** | The authentication token that&#39;s used to authenticate requests to the telephony provider. Your telephony provider gives you this token. | [optional] 
**provider_settings** | [**CustomTelephonyProviderSettings**](CustomTelephonyProviderSettings.md) |  | [optional] 
**provider_sid** | **str** | The account string identifier (SID) for your telephony provider account. Your telephony provider gives you this SID. | [optional] 

## Example

```python
from okta.models.custom_telephony_provider_credential_update_request import CustomTelephonyProviderCredentialUpdateRequest

# TODO update the JSON string below
json = "{}"
# create an instance of CustomTelephonyProviderCredentialUpdateRequest from a JSON string
custom_telephony_provider_credential_update_request_instance = CustomTelephonyProviderCredentialUpdateRequest.from_json(json)
# print the JSON string representation of the object
print(CustomTelephonyProviderCredentialUpdateRequest.to_json())

# convert the object into a dict
custom_telephony_provider_credential_update_request_dict = custom_telephony_provider_credential_update_request_instance.to_dict()
# create an instance of CustomTelephonyProviderCredentialUpdateRequest from a dict
custom_telephony_provider_credential_update_request_from_dict = CustomTelephonyProviderCredentialUpdateRequest.from_dict(custom_telephony_provider_credential_update_request_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


