# SelfServiceRegistrationEmailDomainsCondition

<x-lifecycle-container><x-lifecycle class=\"oie\"></x-lifecycle></x-lifecycle-container>Specifies email domain conditions for the rule

## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**include** | [**List[SelfServiceRegistrationEmailDomainsValue]**](SelfServiceRegistrationEmailDomainsValue.md) | List of email domain patterns to match. Only &#x60;ALL_SUSPICIOUS_EMAIL_DOMAINS&#x60; is supported. | [optional] 

## Example

```python
from okta.models.self_service_registration_email_domains_condition import SelfServiceRegistrationEmailDomainsCondition

# TODO update the JSON string below
json = "{}"
# create an instance of SelfServiceRegistrationEmailDomainsCondition from a JSON string
self_service_registration_email_domains_condition_instance = SelfServiceRegistrationEmailDomainsCondition.from_json(json)
# print the JSON string representation of the object
print(SelfServiceRegistrationEmailDomainsCondition.to_json())

# convert the object into a dict
self_service_registration_email_domains_condition_dict = self_service_registration_email_domains_condition_instance.to_dict()
# create an instance of SelfServiceRegistrationEmailDomainsCondition from a dict
self_service_registration_email_domains_condition_from_dict = SelfServiceRegistrationEmailDomainsCondition.from_dict(self_service_registration_email_domains_condition_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


