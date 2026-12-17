# PreRegistrationError

Standard Okta error envelope for batch pre-registration. When entries fail checks against existing data, such as users, devices, grants, or registration secrets, each entry in `errorCauses[]` identifies the failing entry, so the caller can fix every issue in a single round-trip. When the request fails basic validation, the causes have only an `errorSummary`. 

## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**error_causes** | [**List[PreRegistrationErrorCause]**](PreRegistrationErrorCause.md) | Per-entry validation errors | [optional] 
**error_code** | **str** | An Okta code for this type of error | [optional] 
**error_id** | **str** | A unique identifier for this error. This can be used by Okta Support to help with troubleshooting. | [optional] 
**error_link** | **str** | An Okta code for this type of error | [optional] 
**error_summary** | **str** | A short description of what caused this error. Sometimes this contains dynamically-generated information about your specific error. | [optional] 

## Example

```python
from okta.models.pre_registration_error import PreRegistrationError

# TODO update the JSON string below
json = "{}"
# create an instance of PreRegistrationError from a JSON string
pre_registration_error_instance = PreRegistrationError.from_json(json)
# print the JSON string representation of the object
print(PreRegistrationError.to_json())

# convert the object into a dict
pre_registration_error_dict = pre_registration_error_instance.to_dict()
# create an instance of PreRegistrationError from a dict
pre_registration_error_from_dict = PreRegistrationError.from_dict(pre_registration_error_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


