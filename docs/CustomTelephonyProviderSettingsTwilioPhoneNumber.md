# CustomTelephonyProviderSettingsTwilioPhoneNumber


## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**twilio_phone_number** | **str** | The Twilio phone number that&#39;s used for sending SMS messages or voice calls. You can find this value in your Twilio console.  This method uses Twilio&#39;s [Programmable Messaging API](https://www.twilio.com/docs/messaging). | [optional] 

## Example

```python
from okta.models.custom_telephony_provider_settings_twilio_phone_number import CustomTelephonyProviderSettingsTwilioPhoneNumber

# TODO update the JSON string below
json = "{}"
# create an instance of CustomTelephonyProviderSettingsTwilioPhoneNumber from a JSON string
custom_telephony_provider_settings_twilio_phone_number_instance = CustomTelephonyProviderSettingsTwilioPhoneNumber.from_json(json)
# print the JSON string representation of the object
print(CustomTelephonyProviderSettingsTwilioPhoneNumber.to_json())

# convert the object into a dict
custom_telephony_provider_settings_twilio_phone_number_dict = custom_telephony_provider_settings_twilio_phone_number_instance.to_dict()
# create an instance of CustomTelephonyProviderSettingsTwilioPhoneNumber from a dict
custom_telephony_provider_settings_twilio_phone_number_from_dict = CustomTelephonyProviderSettingsTwilioPhoneNumber.from_dict(custom_telephony_provider_settings_twilio_phone_number_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


