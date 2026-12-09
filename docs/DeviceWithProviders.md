# DeviceWithProviders


## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**created** | **datetime** | Timestamp when the device was created | [optional] [readonly] 
**id** | **str** | Unique key for the device record. This identifier must be unique across all devices. If two or more physical devices report a non-unique device profile attribute (such as a truncated &#x60;profile.udid&#x60;), Okta may map them to the same device record (shared &#x60;id&#x60;), which can cause unexpected behavior. | [optional] [readonly] 
**last_updated** | **datetime** | Timestamp when the device record was last updated. Updates occur when Okta collects and saves device signals during authentication, and when the lifecycle state of the device changes. | [optional] [readonly] 
**profile** | [**DeviceProfile**](DeviceProfile.md) |  | [optional] 
**registration_grants** | [**List[RegistrationGrant]**](RegistrationGrant.md) | Registration grants associated with this device. Present only when the device was pre-registered. Omitted (not an empty array) if no grants exist for the device. | [optional] 
**resource_alternate_id** | **str** |  | [optional] [readonly] 
**resource_display_name** | [**DeviceDisplayName**](DeviceDisplayName.md) |  | [optional] 
**resource_id** | **str** | Alternate key for the &#x60;id&#x60; | [optional] [readonly] 
**resource_type** | **str** |  | [optional] [readonly] [default to 'UDDevice']
**status** | [**DeviceStatus**](DeviceStatus.md) |  | [optional] 
**links** | [**LinksSelfAndFullUsersLifecycle**](LinksSelfAndFullUsersLifecycle.md) |  | [optional] 
**providers** | [**List[DeviceProvider]**](DeviceProvider.md) | List of providers for the device when the &#x60;expand&#x3D;providers&#x60; query parameter is specified | [optional] [readonly] 

## Example

```python
from okta.models.device_with_providers import DeviceWithProviders

# TODO update the JSON string below
json = "{}"
# create an instance of DeviceWithProviders from a JSON string
device_with_providers_instance = DeviceWithProviders.from_json(json)
# print the JSON string representation of the object
print(DeviceWithProviders.to_json())

# convert the object into a dict
device_with_providers_dict = device_with_providers_instance.to_dict()
# create an instance of DeviceWithProviders from a dict
device_with_providers_from_dict = DeviceWithProviders.from_dict(device_with_providers_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


