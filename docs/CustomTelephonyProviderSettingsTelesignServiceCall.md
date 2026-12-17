# CustomTelephonyProviderSettingsTelesignServiceCall


## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**telesign_service** | **str** | The Telesign service identifier used for sending making calls. You can find this value in your Telesign console.  The &#x60;telesignVerifyService&#x60; method uses Telesign&#39;s [Verify API](https://developer.telesign.com/enterprise/docs/verify-api-overview). And the &#x60;telesignVoiceService&#x60; method uses Telesign&#39;s [Voice API](https://developer.telesign.com/enterprise/docs/voice-overview). | [optional] 

## Example

```python
from okta.models.custom_telephony_provider_settings_telesign_service_call import CustomTelephonyProviderSettingsTelesignServiceCall

# TODO update the JSON string below
json = "{}"
# create an instance of CustomTelephonyProviderSettingsTelesignServiceCall from a JSON string
custom_telephony_provider_settings_telesign_service_call_instance = CustomTelephonyProviderSettingsTelesignServiceCall.from_json(json)
# print the JSON string representation of the object
print(CustomTelephonyProviderSettingsTelesignServiceCall.to_json())

# convert the object into a dict
custom_telephony_provider_settings_telesign_service_call_dict = custom_telephony_provider_settings_telesign_service_call_instance.to_dict()
# create an instance of CustomTelephonyProviderSettingsTelesignServiceCall from a dict
custom_telephony_provider_settings_telesign_service_call_from_dict = CustomTelephonyProviderSettingsTelesignServiceCall.from_dict(custom_telephony_provider_settings_telesign_service_call_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


