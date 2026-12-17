# RegistrationGrantRequest


## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**grant_type** | [**RegistrationGrantType**](RegistrationGrantType.md) |  | 

## Example

```python
from okta.models.registration_grant_request import RegistrationGrantRequest

# TODO update the JSON string below
json = "{}"
# create an instance of RegistrationGrantRequest from a JSON string
registration_grant_request_instance = RegistrationGrantRequest.from_json(json)
# print the JSON string representation of the object
print(RegistrationGrantRequest.to_json())

# convert the object into a dict
registration_grant_request_dict = registration_grant_request_instance.to_dict()
# create an instance of RegistrationGrantRequest from a dict
registration_grant_request_from_dict = RegistrationGrantRequest.from_dict(registration_grant_request_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


