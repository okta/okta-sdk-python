# DeviceProvider


## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**payload** | [**OktaVerifyPayload**](OktaVerifyPayload.md) |  | [optional] 
**payload_version** | **str** | The version of the payload schema | [optional] 
**provider** | **str** | The name of the provider | [optional] 

## Example

```python
from okta.models.device_provider import DeviceProvider

# TODO update the JSON string below
json = "{}"
# create an instance of DeviceProvider from a JSON string
device_provider_instance = DeviceProvider.from_json(json)
# print the JSON string representation of the object
print(DeviceProvider.to_json())

# convert the object into a dict
device_provider_dict = device_provider_instance.to_dict()
# create an instance of DeviceProvider from a dict
device_provider_from_dict = DeviceProvider.from_dict(device_provider_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


