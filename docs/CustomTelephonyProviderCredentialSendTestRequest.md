# CustomTelephonyProviderCredentialSendTestRequest


## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**country_code_iso2** | **str** | The country code for the phone number. Use the [Alpha-2 code from ISO 3166-1](https://www.iso.org/obp/ui/#search) for country codes. | [optional] 
**factor** | **str** | The type of test message to send | [optional] 
**phone_number** | **str** | The phone number to which the test message or call is sent | [optional] 

## Example

```python
from okta.models.custom_telephony_provider_credential_send_test_request import CustomTelephonyProviderCredentialSendTestRequest

# TODO update the JSON string below
json = "{}"
# create an instance of CustomTelephonyProviderCredentialSendTestRequest from a JSON string
custom_telephony_provider_credential_send_test_request_instance = CustomTelephonyProviderCredentialSendTestRequest.from_json(json)
# print the JSON string representation of the object
print(CustomTelephonyProviderCredentialSendTestRequest.to_json())

# convert the object into a dict
custom_telephony_provider_credential_send_test_request_dict = custom_telephony_provider_credential_send_test_request_instance.to_dict()
# create an instance of CustomTelephonyProviderCredentialSendTestRequest from a dict
custom_telephony_provider_credential_send_test_request_from_dict = CustomTelephonyProviderCredentialSendTestRequest.from_dict(custom_telephony_provider_credential_send_test_request_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


