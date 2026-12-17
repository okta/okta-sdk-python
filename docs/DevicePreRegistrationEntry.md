# DevicePreRegistrationEntry


## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**display_name** | **str** | Optional. The display name of the device, shown to admins. A new device gets this name, or its &#x60;serialNumber&#x60; if it&#39;s omitted. An existing device is renamed to it. If it&#39;s omitted, the device keeps its current name. | [optional] 
**platform** | [**PreRegistrationPlatform**](PreRegistrationPlatform.md) |  | 
**registration_grants** | [**List[RegistrationGrantRequest]**](RegistrationGrantRequest.md) | Registration grants to associate with this device | 
**serial_number** | **str** | The serial number of the device | 

## Example

```python
from okta.models.device_pre_registration_entry import DevicePreRegistrationEntry

# TODO update the JSON string below
json = "{}"
# create an instance of DevicePreRegistrationEntry from a JSON string
device_pre_registration_entry_instance = DevicePreRegistrationEntry.from_json(json)
# print the JSON string representation of the object
print(DevicePreRegistrationEntry.to_json())

# convert the object into a dict
device_pre_registration_entry_dict = device_pre_registration_entry_instance.to_dict()
# create an instance of DevicePreRegistrationEntry from a dict
device_pre_registration_entry_from_dict = DevicePreRegistrationEntry.from_dict(device_pre_registration_entry_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


