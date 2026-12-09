# PreRegistrationErrorCause

A single per-entry validation error. The standard Okta `ErrorCause` fields identify the failing entry.

## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**error_summary** | **str** |  | [optional] 
**domain** | **str** | Zero-based index of the failing entry in the request array, as a string. Useful for disambiguation when the same &#x60;serialNumber&#x60; appears more than once. | [optional] 
**location** | **str** | Serial number of the failing entry | [optional] 
**location_type** | **str** | Platform of the failing entry | [optional] 
**reason** | **str** | An Okta error code or message key specific to this entry&#39;s failure | [optional] 

## Example

```python
from okta.models.pre_registration_error_cause import PreRegistrationErrorCause

# TODO update the JSON string below
json = "{}"
# create an instance of PreRegistrationErrorCause from a JSON string
pre_registration_error_cause_instance = PreRegistrationErrorCause.from_json(json)
# print the JSON string representation of the object
print(PreRegistrationErrorCause.to_json())

# convert the object into a dict
pre_registration_error_cause_dict = pre_registration_error_cause_instance.to_dict()
# create an instance of PreRegistrationErrorCause from a dict
pre_registration_error_cause_from_dict = PreRegistrationErrorCause.from_dict(pre_registration_error_cause_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


