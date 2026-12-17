# CustomTelephonyProviderCredentialResponse


## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**enabled** | **bool** | Indicates whether the provider is enabled and can be used | [optional] 
**id** | **str** | ID of the custom telephony provider | [optional] 
**is_primary_provider** | **bool** | Indicates whether the provider is the primary telephony provider | [optional] 
**provider_capability** | **str** | The types of telephony operations (SMS or Voice) that you use with your telephony provider.  &#x60;ALL&#x60; is the only valid value. It indicates that your provider can handle both SMS messages and voice calls. You&#39;re not required to use both types of telephony operations, but your provider can support both. | [optional] 
**provider_name** | **str** | Name of the telephony provider | [optional] 
**provider_settings** | [**CustomTelephonyProviderSettings**](CustomTelephonyProviderSettings.md) |  | [optional] 
**provider_sid** | **str** | The account string identifier (SID) for your telephony provider account. Your telephony provider gives you this SID. | [optional] 

## Example

```python
from okta.models.custom_telephony_provider_credential_response import CustomTelephonyProviderCredentialResponse

# TODO update the JSON string below
json = "{}"
# create an instance of CustomTelephonyProviderCredentialResponse from a JSON string
custom_telephony_provider_credential_response_instance = CustomTelephonyProviderCredentialResponse.from_json(json)
# print the JSON string representation of the object
print(CustomTelephonyProviderCredentialResponse.to_json())

# convert the object into a dict
custom_telephony_provider_credential_response_dict = custom_telephony_provider_credential_response_instance.to_dict()
# create an instance of CustomTelephonyProviderCredentialResponse from a dict
custom_telephony_provider_credential_response_from_dict = CustomTelephonyProviderCredentialResponse.from_dict(custom_telephony_provider_credential_response_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


