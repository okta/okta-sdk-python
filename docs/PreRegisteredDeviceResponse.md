# PreRegisteredDeviceResponse


## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**action** | [**PreRegistrationAction**](PreRegistrationAction.md) |  | [optional] 
**created** | **datetime** | Timestamp when the device was created | [optional] [readonly] 
**id** | **str** | Unique key for the device | [optional] [readonly] 
**last_updated** | **datetime** | Timestamp when the device record was last updated | [optional] [readonly] 
**profile** | [**DeviceProfile**](DeviceProfile.md) |  | [optional] 
**registration_grants** | [**List[RegistrationGrant]**](RegistrationGrant.md) | Registration grants associated with this device | [optional] 
**resource_id** | **str** | Alternate key for the &#x60;id&#x60; | [optional] [readonly] 
**resource_type** | **str** |  | [optional] [readonly] [default to 'UDDevice']
**status** | [**DeviceStatus**](DeviceStatus.md) |  | [optional] 
**links** | [**LinksSelfAndLifecycle**](LinksSelfAndLifecycle.md) |  | [optional] 

## Example

```python
from okta.models.pre_registered_device_response import PreRegisteredDeviceResponse

# TODO update the JSON string below
json = "{}"
# create an instance of PreRegisteredDeviceResponse from a JSON string
pre_registered_device_response_instance = PreRegisteredDeviceResponse.from_json(json)
# print the JSON string representation of the object
print(PreRegisteredDeviceResponse.to_json())

# convert the object into a dict
pre_registered_device_response_dict = pre_registered_device_response_instance.to_dict()
# create an instance of PreRegisteredDeviceResponse from a dict
pre_registered_device_response_from_dict = PreRegisteredDeviceResponse.from_dict(pre_registered_device_response_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


