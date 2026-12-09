# AuthenticatorMethodSignedNonceAllOfSettings


## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**algorithms** | [**List[AuthenticatorMethodAlgorithm]**](AuthenticatorMethodAlgorithm.md) |  | [optional] 
**key_protection** | [**PushMethodKeyProtection**](PushMethodKeyProtection.md) |  | [optional] 
**show_sign_in_with_ov** | [**ShowSignInWithOV**](ShowSignInWithOV.md) | Controls whether to show the **Sign in with Okta Verify** button on the Sign-In Widget. This property is deprecated. Use the [&#x60;fastpass.showSignInButton&#x60;](https://developer.okta.com/docs/api/openapi/okta-management/management/tags/policy/other/createpolicyrule#other/createpolicyrule/t&#x3D;request&amp;path&#x3D;&amp;d&#x3D;12/actions/useridentification/settings/securitymethods/fastpass/showsigninbutton) property in a user identification policy rule to show or hide the button instead. This property is omitted from GET responses. PUT requests that include it are rejected. | [optional] 

## Example

```python
from okta.models.authenticator_method_signed_nonce_all_of_settings import AuthenticatorMethodSignedNonceAllOfSettings

# TODO update the JSON string below
json = "{}"
# create an instance of AuthenticatorMethodSignedNonceAllOfSettings from a JSON string
authenticator_method_signed_nonce_all_of_settings_instance = AuthenticatorMethodSignedNonceAllOfSettings.from_json(json)
# print the JSON string representation of the object
print(AuthenticatorMethodSignedNonceAllOfSettings.to_json())

# convert the object into a dict
authenticator_method_signed_nonce_all_of_settings_dict = authenticator_method_signed_nonce_all_of_settings_instance.to_dict()
# create an instance of AuthenticatorMethodSignedNonceAllOfSettings from a dict
authenticator_method_signed_nonce_all_of_settings_from_dict = AuthenticatorMethodSignedNonceAllOfSettings.from_dict(authenticator_method_signed_nonce_all_of_settings_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


