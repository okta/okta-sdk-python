# CustomTelephonyProviderSettingsTwilioVerify


## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**twilio_verify_sid** | **str** | The Twilio Verify Service SID used for sending verification messages or calls. You can find this value in your Twilio console.  This method uses Twilio&#39;s [Verify API](https://www.twilio.com/docs/verify/api). | [optional] 

## Example

```python
from okta.models.custom_telephony_provider_settings_twilio_verify import CustomTelephonyProviderSettingsTwilioVerify

# TODO update the JSON string below
json = "{}"
# create an instance of CustomTelephonyProviderSettingsTwilioVerify from a JSON string
custom_telephony_provider_settings_twilio_verify_instance = CustomTelephonyProviderSettingsTwilioVerify.from_json(json)
# print the JSON string representation of the object
print(CustomTelephonyProviderSettingsTwilioVerify.to_json())

# convert the object into a dict
custom_telephony_provider_settings_twilio_verify_dict = custom_telephony_provider_settings_twilio_verify_instance.to_dict()
# create an instance of CustomTelephonyProviderSettingsTwilioVerify from a dict
custom_telephony_provider_settings_twilio_verify_from_dict = CustomTelephonyProviderSettingsTwilioVerify.from_dict(custom_telephony_provider_settings_twilio_verify_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


