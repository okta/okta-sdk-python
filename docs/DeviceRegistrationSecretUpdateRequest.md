# DeviceRegistrationSecretUpdateRequest


## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**description** | **str** | Admin-friendly label for this registration secret. Must be unique per org. | [optional] 
**max_registrations** | **int** | Maximum number of devices that can be pre-registered with this secret. May be raised or lowered. Lowering below the current &#x60;registrationCount&#x60; is allowed and blocks new pre-registrations with this secret until the count drops below the cap.  | [optional] 
**status** | [**DeviceRegistrationSecretStatus**](DeviceRegistrationSecretStatus.md) |  | [optional] 

## Example

```python
from okta.models.device_registration_secret_update_request import DeviceRegistrationSecretUpdateRequest

# TODO update the JSON string below
json = "{}"
# create an instance of DeviceRegistrationSecretUpdateRequest from a JSON string
device_registration_secret_update_request_instance = DeviceRegistrationSecretUpdateRequest.from_json(json)
# print the JSON string representation of the object
print(DeviceRegistrationSecretUpdateRequest.to_json())

# convert the object into a dict
device_registration_secret_update_request_dict = device_registration_secret_update_request_instance.to_dict()
# create an instance of DeviceRegistrationSecretUpdateRequest from a dict
device_registration_secret_update_request_from_dict = DeviceRegistrationSecretUpdateRequest.from_dict(device_registration_secret_update_request_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


