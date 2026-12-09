# CustomTelephonyProviderSettingsTwilioCallerId


## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**twilio_caller_id** | **str** | The Twilio caller ID that&#39;s used for making calls. You can find this value in your Twilio console.  This method uses Twilio&#39;s [Programmable Voice API](https://www.twilio.com/docs/voice). | [optional] 

## Example

```python
from okta.models.custom_telephony_provider_settings_twilio_caller_id import CustomTelephonyProviderSettingsTwilioCallerId

# TODO update the JSON string below
json = "{}"
# create an instance of CustomTelephonyProviderSettingsTwilioCallerId from a JSON string
custom_telephony_provider_settings_twilio_caller_id_instance = CustomTelephonyProviderSettingsTwilioCallerId.from_json(json)
# print the JSON string representation of the object
print(CustomTelephonyProviderSettingsTwilioCallerId.to_json())

# convert the object into a dict
custom_telephony_provider_settings_twilio_caller_id_dict = custom_telephony_provider_settings_twilio_caller_id_instance.to_dict()
# create an instance of CustomTelephonyProviderSettingsTwilioCallerId from a dict
custom_telephony_provider_settings_twilio_caller_id_from_dict = CustomTelephonyProviderSettingsTwilioCallerId.from_dict(custom_telephony_provider_settings_twilio_caller_id_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


