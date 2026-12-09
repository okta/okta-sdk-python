# AccountLinkedEnrollmentEmbedded

Embedded data for a linked enrollment

## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**last_authenticated_on** | **datetime** | Timestamp of the last successful authentication | [optional] 
**offline_factors** | [**List[OfflineFactor]**](OfflineFactor.md) | Factors that are enrolled for offline authentication on this enrollment. &#x60;offlineFactors&#x60; is only returned for &#x60;desktop_mfa&#x60; enrollments when &#x60;offlineFactors&#x60; is requested with the &#x60;expand&#x60; query parameter. | [optional] 

## Example

```python
from okta.models.account_linked_enrollment_embedded import AccountLinkedEnrollmentEmbedded

# TODO update the JSON string below
json = "{}"
# create an instance of AccountLinkedEnrollmentEmbedded from a JSON string
account_linked_enrollment_embedded_instance = AccountLinkedEnrollmentEmbedded.from_json(json)
# print the JSON string representation of the object
print(AccountLinkedEnrollmentEmbedded.to_json())

# convert the object into a dict
account_linked_enrollment_embedded_dict = account_linked_enrollment_embedded_instance.to_dict()
# create an instance of AccountLinkedEnrollmentEmbedded from a dict
account_linked_enrollment_embedded_from_dict = AccountLinkedEnrollmentEmbedded.from_dict(account_linked_enrollment_embedded_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


