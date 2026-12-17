# DeviceEnrollmentAuthenticatorProfile


## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**device_name** | **str** | The display name of the device | 
**user_id** | **str** | The unique identifier of the user associated with the enrollment | 

## Example

```python
from okta.models.device_enrollment_authenticator_profile import DeviceEnrollmentAuthenticatorProfile

# TODO update the JSON string below
json = "{}"
# create an instance of DeviceEnrollmentAuthenticatorProfile from a JSON string
device_enrollment_authenticator_profile_instance = DeviceEnrollmentAuthenticatorProfile.from_json(json)
# print the JSON string representation of the object
print(DeviceEnrollmentAuthenticatorProfile.to_json())

# convert the object into a dict
device_enrollment_authenticator_profile_dict = device_enrollment_authenticator_profile_instance.to_dict()
# create an instance of DeviceEnrollmentAuthenticatorProfile from a dict
device_enrollment_authenticator_profile_from_dict = DeviceEnrollmentAuthenticatorProfile.from_dict(device_enrollment_authenticator_profile_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


