# AuthenticatorGroupReference

<x-lifecycle-container><x-lifecycle class=\"ea\"></x-lifecycle></x-lifecycle-container>An authenticator group that an authenticator enrollment policy references, with the enrollment requirements (`criteria`) and grace period (`gracePeriod`) that apply to the group in that policy.  Okta considers the enrollment requirements met when the user enrolls the required number of authenticators. The required number of authenticators is determined by the `count` value.   Until the enrollment requirements are met, the group's unenrolled authenticators are required and the user can't finish enrolling. After the user enrolls the required number of authenticators, the group's remaining unenrolled authenticators are optional for enrollment.

## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**authenticator_group_id** | **str** | ID of the referenced authenticator group | 
**criteria** | [**List[AuthenticatorGroupCriteria]**](AuthenticatorGroupCriteria.md) | The enrollment requirements for the group. If you omit this property or set it to an empty array, users aren&#39;t required to enroll any of the group&#39;s authenticators, and all of them are optional for enrollment. | [optional] 
**grace_period** | [**EnrollmentPolicyAuthenticatorGracePeriod**](EnrollmentPolicyAuthenticatorGracePeriod.md) |  | [optional] 
**promotion** | [**EnrollmentPolicyAuthenticatorPromotion**](EnrollmentPolicyAuthenticatorPromotion.md) |  | [optional] 

## Example

```python
from okta.models.authenticator_group_reference import AuthenticatorGroupReference

# TODO update the JSON string below
json = "{}"
# create an instance of AuthenticatorGroupReference from a JSON string
authenticator_group_reference_instance = AuthenticatorGroupReference.from_json(json)
# print the JSON string representation of the object
print(AuthenticatorGroupReference.to_json())

# convert the object into a dict
authenticator_group_reference_dict = authenticator_group_reference_instance.to_dict()
# create an instance of AuthenticatorGroupReference from a dict
authenticator_group_reference_from_dict = AuthenticatorGroupReference.from_dict(authenticator_group_reference_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


