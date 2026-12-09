# AuthenticatorKeyOktaVerifyFastpassAllOfSettings


## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**user_verification** | [**UserVerificationEnum**](UserVerificationEnum.md) |  | [optional] 
**compliance** | [**Compliance**](Compliance.md) |  | [optional] 
**enrollment_security_level** | [**EnrollmentSecurityLevelEnum**](EnrollmentSecurityLevelEnum.md) |  | [optional] 
**user_verification_methods** | [**List[UserVerificationMethodEnum]**](UserVerificationMethodEnum.md) |  | [optional] 
**app_instance_id** | **str** | The application instance ID | [optional] 

## Example

```python
from okta.models.authenticator_key_okta_verify_fastpass_all_of_settings import AuthenticatorKeyOktaVerifyFastpassAllOfSettings

# TODO update the JSON string below
json = "{}"
# create an instance of AuthenticatorKeyOktaVerifyFastpassAllOfSettings from a JSON string
authenticator_key_okta_verify_fastpass_all_of_settings_instance = AuthenticatorKeyOktaVerifyFastpassAllOfSettings.from_json(json)
# print the JSON string representation of the object
print(AuthenticatorKeyOktaVerifyFastpassAllOfSettings.to_json())

# convert the object into a dict
authenticator_key_okta_verify_fastpass_all_of_settings_dict = authenticator_key_okta_verify_fastpass_all_of_settings_instance.to_dict()
# create an instance of AuthenticatorKeyOktaVerifyFastpassAllOfSettings from a dict
authenticator_key_okta_verify_fastpass_all_of_settings_from_dict = AuthenticatorKeyOktaVerifyFastpassAllOfSettings.from_dict(authenticator_key_okta_verify_fastpass_all_of_settings_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


