# EnrollmentPolicyAuthenticatorPromotion

<x-lifecycle-container><x-lifecycle class=\"oie\"></x-lifecycle></x-lifecycle-container>Configures a non-blocking passkey enrollment promotion (a soft nudge) for the authenticator. The promotion prompts eligible users to enroll a passkey on sign-in but never forces enrollment. It's only valid on the `webauthn` authenticator and only when [`self`](/openapi/okta-management/management/tags/policy/other/createpolicy#other/createpolicy/t=request&path=&d=1/settings/authenticators/enroll/self) is `OPTIONAL`.

## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**cooldown** | [**AuthenticatorPromotionCooldown**](AuthenticatorPromotionCooldown.md) |  | 
**skip_count** | **int** | The number of times the user can skip the nudge before prompting stops permanently. A value of &#x60;0&#x60; means the nudge is never limited by skip count. | [optional] 
**type** | **str** | The promotion period type. Defines when prompting stops permanently for a user.  * &#x60;BY_SKIP_COUNT&#x60;: Prompting stops after the user skips the nudge &#x60;skipCount&#x60; times. | 

## Example

```python
from okta.models.enrollment_policy_authenticator_promotion import EnrollmentPolicyAuthenticatorPromotion

# TODO update the JSON string below
json = "{}"
# create an instance of EnrollmentPolicyAuthenticatorPromotion from a JSON string
enrollment_policy_authenticator_promotion_instance = EnrollmentPolicyAuthenticatorPromotion.from_json(json)
# print the JSON string representation of the object
print(EnrollmentPolicyAuthenticatorPromotion.to_json())

# convert the object into a dict
enrollment_policy_authenticator_promotion_dict = enrollment_policy_authenticator_promotion_instance.to_dict()
# create an instance of EnrollmentPolicyAuthenticatorPromotion from a dict
enrollment_policy_authenticator_promotion_from_dict = EnrollmentPolicyAuthenticatorPromotion.from_dict(enrollment_policy_authenticator_promotion_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


