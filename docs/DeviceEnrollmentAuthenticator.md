# DeviceEnrollmentAuthenticator


## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**created** | **datetime** | Timestamp when the enrollment authenticator was created | [readonly] 
**id** | **str** | The unique identifier of the enrollment authenticator | [readonly] 
**key** | **str** | The authenticator key. For example: &#x60;okta_verify&#x60;. | 
**last_updated** | **datetime** | Timestamp when the enrollment authenticator was last updated | [readonly] 
**last_verified** | **datetime** | Timestamp when the enrollment authenticator was last verified | [optional] [readonly] 
**name** | **str** | The authenticator display name | 
**nickname** | **str** | A user-friendly name for the enrollment authenticator | [optional] 
**profile** | [**DeviceEnrollmentAuthenticatorProfile**](DeviceEnrollmentAuthenticatorProfile.md) |  | [optional] 
**status** | **str** | Status of the enrollment | 
**type** | [**AuthenticatorType**](AuthenticatorType.md) |  | 
**links** | [**DeviceEnrollmentAuthenticatorLinks**](DeviceEnrollmentAuthenticatorLinks.md) |  | 

## Example

```python
from okta.models.device_enrollment_authenticator import DeviceEnrollmentAuthenticator

# TODO update the JSON string below
json = "{}"
# create an instance of DeviceEnrollmentAuthenticator from a JSON string
device_enrollment_authenticator_instance = DeviceEnrollmentAuthenticator.from_json(json)
# print the JSON string representation of the object
print(DeviceEnrollmentAuthenticator.to_json())

# convert the object into a dict
device_enrollment_authenticator_dict = device_enrollment_authenticator_instance.to_dict()
# create an instance of DeviceEnrollmentAuthenticator from a dict
device_enrollment_authenticator_from_dict = DeviceEnrollmentAuthenticator.from_dict(device_enrollment_authenticator_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


