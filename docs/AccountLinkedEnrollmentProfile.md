# AccountLinkedEnrollmentProfile

Profile details for a linked enrollment

## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**authentication_method** | **str** | Authentication method used for the enrollment | [optional] 

## Example

```python
from okta.models.account_linked_enrollment_profile import AccountLinkedEnrollmentProfile

# TODO update the JSON string below
json = "{}"
# create an instance of AccountLinkedEnrollmentProfile from a JSON string
account_linked_enrollment_profile_instance = AccountLinkedEnrollmentProfile.from_json(json)
# print the JSON string representation of the object
print(AccountLinkedEnrollmentProfile.to_json())

# convert the object into a dict
account_linked_enrollment_profile_dict = account_linked_enrollment_profile_instance.to_dict()
# create an instance of AccountLinkedEnrollmentProfile from a dict
account_linked_enrollment_profile_from_dict = AccountLinkedEnrollmentProfile.from_dict(account_linked_enrollment_profile_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


