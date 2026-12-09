# DeviceEnrollmentAuthenticatorLinks


## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**device** | [**HrefObject**](HrefObject.md) |  | [optional] 
**var_self** | [**HrefObject**](HrefObject.md) |  | [optional] 

## Example

```python
from okta.models.device_enrollment_authenticator_links import DeviceEnrollmentAuthenticatorLinks

# TODO update the JSON string below
json = "{}"
# create an instance of DeviceEnrollmentAuthenticatorLinks from a JSON string
device_enrollment_authenticator_links_instance = DeviceEnrollmentAuthenticatorLinks.from_json(json)
# print the JSON string representation of the object
print(DeviceEnrollmentAuthenticatorLinks.to_json())

# convert the object into a dict
device_enrollment_authenticator_links_dict = device_enrollment_authenticator_links_instance.to_dict()
# create an instance of DeviceEnrollmentAuthenticatorLinks from a dict
device_enrollment_authenticator_links_from_dict = DeviceEnrollmentAuthenticatorLinks.from_dict(device_enrollment_authenticator_links_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


