# AuthenticatorMethodWebAuthnAllOfSettings

The settings for the Passkey (FIDO2 WebAuthn) authenticator method

## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**aaguid_groups** | [**List[AAGUIDGroupObject]**](AAGUIDGroupObject.md) | The FIDO2 Authenticator Attestation Global Unique Identifiers (AAGUID) groups available to the Passkey (FIDO2 WebAuthn) authenticator | [optional] 
**user_verification** | [**UserVerificationEnumEnrollment**](UserVerificationEnumEnrollment.md) |  | [optional] 
**user_verification_for_verify** | [**UserVerificationEnumForVerify**](UserVerificationEnumForVerify.md) |  | [optional] 
**attachment** | [**WebAuthnAttachmentEnum**](WebAuthnAttachmentEnum.md) |  | [optional] 
**rp_id** | [**WebAuthnRpId**](WebAuthnRpId.md) |  | [optional] 
**enable_autofill_ui** | **bool** | &lt;x-lifecycle-container&gt;&lt;x-lifecycle class&#x3D;\&quot;ea\&quot;&gt;&lt;/x-lifecycle&gt;&lt;/x-lifecycle-container&gt;Enables the passkeys autofill UI to display available WebAuthn discoverable credentials (\&quot;resident key\&quot;) from the Sign-In Widget username field | [optional] [default to False]
**resident_key_requirement** | [**WebAuthnSettingResidentKeyRequirement**](WebAuthnSettingResidentKeyRequirement.md) |  | [optional] [default to WebAuthnSettingResidentKeyRequirement.REQUIRED]
**show_sign_in_with_a_passkey_button** | **bool** | Indicates whether the **Sign in with a passkey** button on the Sign-In Widget is shown. This property is deprecated. Use the [&#x60;passkey.showSignInButton&#x60;](https://developer.okta.com/docs/api/openapi/okta-management/management/tags/policy/other/createpolicyrule#other/createpolicyrule/t&#x3D;request&amp;path&#x3D;&amp;d&#x3D;12/actions/useridentification/settings/securitymethods/passkey/showsigninbutton) property in a user identification policy rule to show or hide the button instead. This property is omitted from GET responses. PUT requests that include it are rejected. | [optional] 
**cert_based_attestation_validation** | **bool** | Indicates whether certificate-based attestation validation is enabled. When enabled, the authenticator&#39;s attestation certificate is validated against known root certificates (custom AAGUIDs with associated certificates or the [FIDO Metadata Service](https://fidoalliance.org/metadata/)) to ensure its validity. | [optional] [default to False]
**hardware_protected** | **bool** | Indicates whether the authenticator is required to store the private key on a hardware component | [optional] [default to False]
**fips_compliant** | **bool** | Indicates whether the authenticator is required to be [Federal Information Processing Standards (FIPS)](https://csrc.nist.gov/glossary/term/federal_information_processing_standard) compliant | [optional] [default to False]
**allow_syncable_passkeys** | **bool** | Indicates whether syncable passkeys are allowed. When enabled, users can register passkeys that are synchronized across their devices by using platform-specific mechanisms (such as iCloud Keychain for Apple devices or Google Password Manager for Android devices). | [optional] [default to True]

## Example

```python
from okta.models.authenticator_method_web_authn_all_of_settings import AuthenticatorMethodWebAuthnAllOfSettings

# TODO update the JSON string below
json = "{}"
# create an instance of AuthenticatorMethodWebAuthnAllOfSettings from a JSON string
authenticator_method_web_authn_all_of_settings_instance = AuthenticatorMethodWebAuthnAllOfSettings.from_json(json)
# print the JSON string representation of the object
print(AuthenticatorMethodWebAuthnAllOfSettings.to_json())

# convert the object into a dict
authenticator_method_web_authn_all_of_settings_dict = authenticator_method_web_authn_all_of_settings_instance.to_dict()
# create an instance of AuthenticatorMethodWebAuthnAllOfSettings from a dict
authenticator_method_web_authn_all_of_settings_from_dict = AuthenticatorMethodWebAuthnAllOfSettings.from_dict(authenticator_method_web_authn_all_of_settings_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


