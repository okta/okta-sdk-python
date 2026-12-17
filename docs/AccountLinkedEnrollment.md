# AccountLinkedEnrollment

An enrollment linked to an OS account

## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**created** | **datetime** | Timestamp when the enrollment was created | [optional] [readonly] 
**id** | **str** | Unique identifier of the enrollment | [optional] [readonly] 
**last_updated** | **datetime** | Timestamp when the enrollment was last updated | [optional] [readonly] 
**profile** | [**AccountLinkedEnrollmentProfile**](AccountLinkedEnrollmentProfile.md) |  | [optional] 
**status** | **str** | Status of the enrollment. Possible values depend on &#x60;type&#x60;. For &#x60;platform_sso&#x60; - &#x60;ACTIVE&#x60;, &#x60;SUSPENDED&#x60;, &#x60;REVOKED&#x60;. For &#x60;desktop_mfa&#x60; - &#x60;ACTIVE&#x60;, &#x60;DELETED&#x60;. | [optional] 
**type** | **str** | Type of the linked enrollment | [optional] 
**embedded** | [**AccountLinkedEnrollmentEmbedded**](AccountLinkedEnrollmentEmbedded.md) |  | [optional] 

## Example

```python
from okta.models.account_linked_enrollment import AccountLinkedEnrollment

# TODO update the JSON string below
json = "{}"
# create an instance of AccountLinkedEnrollment from a JSON string
account_linked_enrollment_instance = AccountLinkedEnrollment.from_json(json)
# print the JSON string representation of the object
print(AccountLinkedEnrollment.to_json())

# convert the object into a dict
account_linked_enrollment_dict = account_linked_enrollment_instance.to_dict()
# create an instance of AccountLinkedEnrollment from a dict
account_linked_enrollment_from_dict = AccountLinkedEnrollment.from_dict(account_linked_enrollment_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


