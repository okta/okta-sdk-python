# SelfServiceRegistrationPolicy

<x-lifecycle-container><x-lifecycle class=\"oie\"></x-lifecycle></x-lifecycle-container>Represents a Self-service Registration Policy. Use this policy to control self-service registration attempts based on network zones and email domain checks. Use the [Map a resource to a policy](https://developer.okta.com/docs/api/openapi/okta-management/management/tags/policy/other/mapresourcetopolicy) API to link this policy to a Profile Enrollment policy.

## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**conditions** | **str** | Policy conditions aren&#39;t supported for this policy type. | [optional] 

## Example

```python
from okta.models.self_service_registration_policy import SelfServiceRegistrationPolicy

# TODO update the JSON string below
json = "{}"
# create an instance of SelfServiceRegistrationPolicy from a JSON string
self_service_registration_policy_instance = SelfServiceRegistrationPolicy.from_json(json)
# print the JSON string representation of the object
print(SelfServiceRegistrationPolicy.to_json())

# convert the object into a dict
self_service_registration_policy_dict = self_service_registration_policy_instance.to_dict()
# create an instance of SelfServiceRegistrationPolicy from a dict
self_service_registration_policy_from_dict = SelfServiceRegistrationPolicy.from_dict(self_service_registration_policy_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


