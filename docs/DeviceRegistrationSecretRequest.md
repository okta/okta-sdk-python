# DeviceRegistrationSecretRequest


## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**description** | **str** | Admin-friendly label for this registration secret. Must be unique per org. | 
**max_registrations** | **int** | Maximum number of devices that can be pre-registered with this secret. The cap bounds the blast radius of a leaked secret. Admins must size it to the fleet they intend to register with this secret.  | 

## Example

```python
from okta.models.device_registration_secret_request import DeviceRegistrationSecretRequest

# TODO update the JSON string below
json = "{}"
# create an instance of DeviceRegistrationSecretRequest from a JSON string
device_registration_secret_request_instance = DeviceRegistrationSecretRequest.from_json(json)
# print the JSON string representation of the object
print(DeviceRegistrationSecretRequest.to_json())

# convert the object into a dict
device_registration_secret_request_dict = device_registration_secret_request_instance.to_dict()
# create an instance of DeviceRegistrationSecretRequest from a dict
device_registration_secret_request_from_dict = DeviceRegistrationSecretRequest.from_dict(device_registration_secret_request_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


