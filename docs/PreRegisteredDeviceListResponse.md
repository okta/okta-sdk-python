# PreRegisteredDeviceListResponse

A registration grant and the device that holds it, as returned when listing or retrieving grants. It includes the device's profile, so you can match the grant to the serial number and platform you posted. Unlike the POST response, it doesn't include the device's status or timestamps. To get them, follow `_links.self`. 

## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**id** | **str** | Unique key for the device | [optional] [readonly] 
**profile** | [**DeviceProfile**](DeviceProfile.md) |  | [optional] 
**registration_grants** | [**List[RegistrationGrant]**](RegistrationGrant.md) | The registration grant. Each entry has exactly one. | [optional] 
**resource_id** | **str** | Alternate key for the &#x60;id&#x60; | [optional] [readonly] 
**resource_type** | **str** |  | [optional] [readonly] [default to 'UDDevice']
**links** | [**LinksSelfAndLifecycle**](LinksSelfAndLifecycle.md) |  | [optional] 

## Example

```python
from okta.models.pre_registered_device_list_response import PreRegisteredDeviceListResponse

# TODO update the JSON string below
json = "{}"
# create an instance of PreRegisteredDeviceListResponse from a JSON string
pre_registered_device_list_response_instance = PreRegisteredDeviceListResponse.from_json(json)
# print the JSON string representation of the object
print(PreRegisteredDeviceListResponse.to_json())

# convert the object into a dict
pre_registered_device_list_response_dict = pre_registered_device_list_response_instance.to_dict()
# create an instance of PreRegisteredDeviceListResponse from a dict
pre_registered_device_list_response_from_dict = PreRegisteredDeviceListResponse.from_dict(pre_registered_device_list_response_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


