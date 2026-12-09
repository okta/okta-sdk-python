# AuthenticatorEnrollmentPolicyAuthenticatorSettingsEnroll

Enrollment requirements for the authenticator

## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**var_self** | [**AuthenticatorEnrollmentPolicyAuthenticatorStatus**](AuthenticatorEnrollmentPolicyAuthenticatorStatus.md) |  | [optional] [default to AuthenticatorEnrollmentPolicyAuthenticatorStatus.NOT_ALLOWED]
**auto_enroll** | **bool** | &lt;x-lifecycle class&#x3D;\&quot;oie\&quot;&gt;&lt;/x-lifecycle&gt; Controls whether the email authenticator is automatically enrolled for users during sign-up, user account creation, or if the user&#39;s profile email address is changed or updated.    * &#x60;true&#x60; or &#x60;null&#x60;: The email authenticator is auto-enrolled. This is the default behavior for the email authenticator in Identity Engine.   * &#x60;false&#x60;: The email authenticator auto-enrollment is skipped. Users see email as an optional authenticator during enrollment and can choose to skip it.    &gt; **Note:** &#x60;autoEnroll&#x60; can only be set to &#x60;false&#x60; when [&#x60;self&#x60;](/openapi/okta-management/management/tags/policy/other/createpolicy#other/createpolicy/t&#x3D;request&amp;path&#x3D;&amp;d&#x3D;1/settings/authenticators/enroll/self) is &#x60;OPTIONAL&#x60; or &#x60;NOT_ALLOWED&#x60;. This property is only available if the Email auto-enrollment and recovery control [self-service EA](/openapi/okta-management/guides/release-lifecycle/#early-access-ea) feature is enabled. | [optional] 
**grace_period** | [**EnrollmentPolicyAuthenticatorGracePeriod**](EnrollmentPolicyAuthenticatorGracePeriod.md) |  | [optional] 
**promotion** | [**EnrollmentPolicyAuthenticatorPromotion**](EnrollmentPolicyAuthenticatorPromotion.md) |  | [optional] 

## Example

```python
from okta.models.authenticator_enrollment_policy_authenticator_settings_enroll import AuthenticatorEnrollmentPolicyAuthenticatorSettingsEnroll

# TODO update the JSON string below
json = "{}"
# create an instance of AuthenticatorEnrollmentPolicyAuthenticatorSettingsEnroll from a JSON string
authenticator_enrollment_policy_authenticator_settings_enroll_instance = AuthenticatorEnrollmentPolicyAuthenticatorSettingsEnroll.from_json(json)
# print the JSON string representation of the object
print(AuthenticatorEnrollmentPolicyAuthenticatorSettingsEnroll.to_json())

# convert the object into a dict
authenticator_enrollment_policy_authenticator_settings_enroll_dict = authenticator_enrollment_policy_authenticator_settings_enroll_instance.to_dict()
# create an instance of AuthenticatorEnrollmentPolicyAuthenticatorSettingsEnroll from a dict
authenticator_enrollment_policy_authenticator_settings_enroll_from_dict = AuthenticatorEnrollmentPolicyAuthenticatorSettingsEnroll.from_dict(authenticator_enrollment_policy_authenticator_settings_enroll_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


