# CustomTelephonyProviderSettingsTelesignServiceSms


## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**telesign_service** | **str** | The Telesign service identifier used for sending SMS messages. You can find this value in your Telesign console.  The &#x60;telesignVerifyService&#x60; method uses Telesign&#39;s [Verify API](https://developer.telesign.com/enterprise/docs/verify-api-overview). And the &#x60;telesignMessagingService&#x60; method uses Telesign&#39;s [SMS](https://developer.telesign.com/enterprise/docs/voice-overview) and [Messaging](https://developer.telesign.com/enterprise/docs/messaging-overview) APIs. | [optional] 

## Example

```python
from okta.models.custom_telephony_provider_settings_telesign_service_sms import CustomTelephonyProviderSettingsTelesignServiceSms

# TODO update the JSON string below
json = "{}"
# create an instance of CustomTelephonyProviderSettingsTelesignServiceSms from a JSON string
custom_telephony_provider_settings_telesign_service_sms_instance = CustomTelephonyProviderSettingsTelesignServiceSms.from_json(json)
# print the JSON string representation of the object
print(CustomTelephonyProviderSettingsTelesignServiceSms.to_json())

# convert the object into a dict
custom_telephony_provider_settings_telesign_service_sms_dict = custom_telephony_provider_settings_telesign_service_sms_instance.to_dict()
# create an instance of CustomTelephonyProviderSettingsTelesignServiceSms from a dict
custom_telephony_provider_settings_telesign_service_sms_from_dict = CustomTelephonyProviderSettingsTelesignServiceSms.from_dict(custom_telephony_provider_settings_telesign_service_sms_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


