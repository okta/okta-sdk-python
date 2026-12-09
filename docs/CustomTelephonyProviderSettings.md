# CustomTelephonyProviderSettings

Settings for custom telephony provider.  These settings vary based on the telephony provider and the type of telephony operation (SMS or Voice). For `sms` and `call`, you can select one method per telephony operation (`sms` and `call`) for sending messages or voice calls.  > **Note:** Configure your telephony provider settings before selecting the methods for sending SMS messages or making voice calls. For example, if you select Twilio as your telephony provider, and you want to send SMS messages using Twilio's Verify Service, ensure that you have the Verify Service set up in your Twilio account. You can then use the `twilioVerifySid` field under `sms` to provide the necessary SID.

## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**call** | [**CustomTelephonyProviderSettingsCall**](CustomTelephonyProviderSettingsCall.md) |  | [optional] 
**sms** | [**CustomTelephonyProviderSettingsSms**](CustomTelephonyProviderSettingsSms.md) |  | [optional] 

## Example

```python
from okta.models.custom_telephony_provider_settings import CustomTelephonyProviderSettings

# TODO update the JSON string below
json = "{}"
# create an instance of CustomTelephonyProviderSettings from a JSON string
custom_telephony_provider_settings_instance = CustomTelephonyProviderSettings.from_json(json)
# print the JSON string representation of the object
print(CustomTelephonyProviderSettings.to_json())

# convert the object into a dict
custom_telephony_provider_settings_dict = custom_telephony_provider_settings_instance.to_dict()
# create an instance of CustomTelephonyProviderSettings from a dict
custom_telephony_provider_settings_from_dict = CustomTelephonyProviderSettings.from_dict(custom_telephony_provider_settings_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


