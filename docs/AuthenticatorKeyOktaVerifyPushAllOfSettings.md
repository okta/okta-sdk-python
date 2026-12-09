# AuthenticatorKeyOktaVerifyPushAllOfSettings


## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**channel_binding** | [**ChannelBinding**](ChannelBinding.md) |  | [optional] 
**user_verification** | [**UserVerificationEnum**](UserVerificationEnum.md) |  | [optional] 
**compliance** | [**Compliance**](Compliance.md) |  | [optional] 
**enrollment_security_level** | [**EnrollmentSecurityLevelEnum**](EnrollmentSecurityLevelEnum.md) |  | [optional] 
**user_verification_methods** | [**List[UserVerificationMethodEnum]**](UserVerificationMethodEnum.md) |  | [optional] 
**app_instance_id** | **str** | The application instance ID | [optional] 

## Example

```python
from okta.models.authenticator_key_okta_verify_push_all_of_settings import AuthenticatorKeyOktaVerifyPushAllOfSettings

# TODO update the JSON string below
json = "{}"
# create an instance of AuthenticatorKeyOktaVerifyPushAllOfSettings from a JSON string
authenticator_key_okta_verify_push_all_of_settings_instance = AuthenticatorKeyOktaVerifyPushAllOfSettings.from_json(json)
# print the JSON string representation of the object
print(AuthenticatorKeyOktaVerifyPushAllOfSettings.to_json())

# convert the object into a dict
authenticator_key_okta_verify_push_all_of_settings_dict = authenticator_key_okta_verify_push_all_of_settings_instance.to_dict()
# create an instance of AuthenticatorKeyOktaVerifyPushAllOfSettings from a dict
authenticator_key_okta_verify_push_all_of_settings_from_dict = AuthenticatorKeyOktaVerifyPushAllOfSettings.from_dict(authenticator_key_okta_verify_push_all_of_settings_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


