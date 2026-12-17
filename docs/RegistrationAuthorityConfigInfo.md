# RegistrationAuthorityConfigInfo

Protocol-specific settings for the configuration. It's an empty object for a static or dynamic challenge, and carries the Microsoft Entra ID application settings for a delegated Microsoft Intune challenge.  Okta needs `provider`, `aadClientId`, `aadClientSecret`, and `aadAuthority` to validate Intune SCEP requests, and rejects a request that sends any property not listed here with a `400`. The v1 create operations require all four. A renewal requires none of them: each one falls back to the configuration being cloned, so you send only what you want to change — see `ParallelScepConfig`.

## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**aad_authority** | **str** | The Microsoft Entra ID tenant domain that Okta authenticates against, for example &#x60;example.onmicrosoft.com&#x60; | [optional] 
**aad_client_id** | **str** | The client ID of the Microsoft Entra ID application that Okta uses to validate Microsoft Intune SCEP requests | [optional] 
**aad_client_secret** | **str** | The client secret of the Microsoft Entra ID application. Write-only — it&#39;s never returned in a response. | [optional] 
**provider** | **str** | The mobile device management provider that validates the challenge. Use &#x60;INTUNE&#x60; for Microsoft Intune. | [optional] 

## Example

```python
from okta.models.registration_authority_config_info import RegistrationAuthorityConfigInfo

# TODO update the JSON string below
json = "{}"
# create an instance of RegistrationAuthorityConfigInfo from a JSON string
registration_authority_config_info_instance = RegistrationAuthorityConfigInfo.from_json(json)
# print the JSON string representation of the object
print(RegistrationAuthorityConfigInfo.to_json())

# convert the object into a dict
registration_authority_config_info_dict = registration_authority_config_info_instance.to_dict()
# create an instance of RegistrationAuthorityConfigInfo from a dict
registration_authority_config_info_from_dict = RegistrationAuthorityConfigInfo.from_dict(registration_authority_config_info_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


