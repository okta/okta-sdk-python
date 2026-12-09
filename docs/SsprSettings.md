# SsprSettings

<x-lifecycle class=\"oie\"></x-lifecycle> Describes other behavioral settings that apply to the self-service password reset (SSPR) process

## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**allow_recovery_email_without_enrollment** | **bool** | &lt;x-lifecycle class&#x3D;\&quot;oie\&quot;&gt;&lt;/x-lifecycle&gt; Controls whether a user can receive a password recovery email at their profile email address even if they haven&#39;t enrolled email as an authenticator.  * &#x60;true&#x60;: Email appears as a recovery option during password reset and account unlock for users without an enrolled email authenticator. The recovery OTP is sent to the email address on the user&#39;s profile. * &#x60;false&#x60; or &#x60;null&#x60;: Email recovery requires an enrolled email authenticator. This is the default behavior for Identity Engine orgs.  For orgs that have migrated from Classic Engine to Identity Engine, &#x60;allowRecoveryEmailWithoutEnrollment&#x60; is set to &#x60;true&#x60;. It&#39;s set to &#x60;true&#x60; by the migration action to preserve Classic Engine behavior where recovery emails are always sent to the profile email address regardless of the user&#39;s enrollment state.  &gt; **Note:** This property is only available if the Email auto-enrollment and recovery control [self-service EA](/openapi/okta-management/guides/release-lifecycle/#early-access-ea) feature is enabled. | [optional] 

## Example

```python
from okta.models.sspr_settings import SsprSettings

# TODO update the JSON string below
json = "{}"
# create an instance of SsprSettings from a JSON string
sspr_settings_instance = SsprSettings.from_json(json)
# print the JSON string representation of the object
print(SsprSettings.to_json())

# convert the object into a dict
sspr_settings_dict = sspr_settings_instance.to_dict()
# create an instance of SsprSettings from a dict
sspr_settings_from_dict = SsprSettings.from_dict(sspr_settings_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


