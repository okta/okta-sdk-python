# CustomTelephonyProviderSettingsSms

Method for sending SMS messages. Choose one method for sending SMS messages based on your telephony provider setup.

## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**twilio_verify_sid** | **str** | The Twilio Verify Service SID used for sending verification messages or calls. You can find this value in your Twilio console.  This method uses Twilio&#39;s [Verify API](https://www.twilio.com/docs/verify/api). | [optional] 
**twilio_phone_number** | **str** | The Twilio phone number that&#39;s used for sending SMS messages or voice calls. You can find this value in your Twilio console.  This method uses Twilio&#39;s [Programmable Messaging API](https://www.twilio.com/docs/messaging). | [optional] 
**twilio_message_sid** | **str** | The Twilio Messaging Service SID used for sending SMS messages. You can find this value in your Twilio console.  This method uses Twilio&#39;s [Programmable Messaging API](https://www.twilio.com/docs/messaging). | [optional] 
**telesign_service** | **str** | The Telesign service identifier used for sending SMS messages. You can find this value in your Telesign console.  The &#x60;telesignVerifyService&#x60; method uses Telesign&#39;s [Verify API](https://developer.telesign.com/enterprise/docs/verify-api-overview). And the &#x60;telesignMessagingService&#x60; method uses Telesign&#39;s [SMS](https://developer.telesign.com/enterprise/docs/voice-overview) and [Messaging](https://developer.telesign.com/enterprise/docs/messaging-overview) APIs. | [optional] 

## Example

```python
from okta.models.custom_telephony_provider_settings_sms import CustomTelephonyProviderSettingsSms

# TODO update the JSON string below
json = "{}"
# create an instance of CustomTelephonyProviderSettingsSms from a JSON string
custom_telephony_provider_settings_sms_instance = CustomTelephonyProviderSettingsSms.from_json(json)
# print the JSON string representation of the object
print(CustomTelephonyProviderSettingsSms.to_json())

# convert the object into a dict
custom_telephony_provider_settings_sms_dict = custom_telephony_provider_settings_sms_instance.to_dict()
# create an instance of CustomTelephonyProviderSettingsSms from a dict
custom_telephony_provider_settings_sms_from_dict = CustomTelephonyProviderSettingsSms.from_dict(custom_telephony_provider_settings_sms_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


