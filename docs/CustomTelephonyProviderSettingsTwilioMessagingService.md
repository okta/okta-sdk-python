# CustomTelephonyProviderSettingsTwilioMessagingService


## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**twilio_message_sid** | **str** | The Twilio Messaging Service SID used for sending SMS messages. You can find this value in your Twilio console.  This method uses Twilio&#39;s [Programmable Messaging API](https://www.twilio.com/docs/messaging). | [optional] 

## Example

```python
from okta.models.custom_telephony_provider_settings_twilio_messaging_service import CustomTelephonyProviderSettingsTwilioMessagingService

# TODO update the JSON string below
json = "{}"
# create an instance of CustomTelephonyProviderSettingsTwilioMessagingService from a JSON string
custom_telephony_provider_settings_twilio_messaging_service_instance = CustomTelephonyProviderSettingsTwilioMessagingService.from_json(json)
# print the JSON string representation of the object
print(CustomTelephonyProviderSettingsTwilioMessagingService.to_json())

# convert the object into a dict
custom_telephony_provider_settings_twilio_messaging_service_dict = custom_telephony_provider_settings_twilio_messaging_service_instance.to_dict()
# create an instance of CustomTelephonyProviderSettingsTwilioMessagingService from a dict
custom_telephony_provider_settings_twilio_messaging_service_from_dict = CustomTelephonyProviderSettingsTwilioMessagingService.from_dict(custom_telephony_provider_settings_twilio_messaging_service_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


