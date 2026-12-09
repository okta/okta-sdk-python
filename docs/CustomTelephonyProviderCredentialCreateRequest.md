# CustomTelephonyProviderCredentialCreateRequest

Create custom telephony provider credentials

## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**provider_auth_token** | **str** | The authentication token that&#39;s used to authenticate requests to the telephony provider. Your telephony provider gives you this token. | [optional] 
**provider_capability** | **str** | The types of telephony operations (SMS or Voice) that you use with your telephony provider.  &#x60;ALL&#x60; is the only valid value. It indicates that your provider can handle both SMS messages and voice calls. You&#39;re not required to use both types of telephony operations, but your provider can support both. | [optional] 
**provider_name** | **str** | The name of the telephony provider | [optional] 
**provider_settings** | [**CustomTelephonyProviderSettings**](CustomTelephonyProviderSettings.md) |  | [optional] 
**provider_sid** | **str** | The account string identifier (SID) for your telephony provider account. Your telephony provider gives you this SID. | [optional] 

## Example

```python
from okta.models.custom_telephony_provider_credential_create_request import CustomTelephonyProviderCredentialCreateRequest

# TODO update the JSON string below
json = "{}"
# create an instance of CustomTelephonyProviderCredentialCreateRequest from a JSON string
custom_telephony_provider_credential_create_request_instance = CustomTelephonyProviderCredentialCreateRequest.from_json(json)
# print the JSON string representation of the object
print(CustomTelephonyProviderCredentialCreateRequest.to_json())

# convert the object into a dict
custom_telephony_provider_credential_create_request_dict = custom_telephony_provider_credential_create_request_instance.to_dict()
# create an instance of CustomTelephonyProviderCredentialCreateRequest from a dict
custom_telephony_provider_credential_create_request_from_dict = CustomTelephonyProviderCredentialCreateRequest.from_dict(custom_telephony_provider_credential_create_request_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


