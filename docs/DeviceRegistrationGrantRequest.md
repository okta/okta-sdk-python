# DeviceRegistrationGrantRequest


## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**registration_secret_id** | **str** | ID of the registration secret (from &#x60;POST /device-identity/api/v1/registration-secrets&#x60;) | 

## Example

```python
from okta.models.device_registration_grant_request import DeviceRegistrationGrantRequest

# TODO update the JSON string below
json = "{}"
# create an instance of DeviceRegistrationGrantRequest from a JSON string
device_registration_grant_request_instance = DeviceRegistrationGrantRequest.from_json(json)
# print the JSON string representation of the object
print(DeviceRegistrationGrantRequest.to_json())

# convert the object into a dict
device_registration_grant_request_dict = device_registration_grant_request_instance.to_dict()
# create an instance of DeviceRegistrationGrantRequest from a dict
device_registration_grant_request_from_dict = DeviceRegistrationGrantRequest.from_dict(device_registration_grant_request_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


