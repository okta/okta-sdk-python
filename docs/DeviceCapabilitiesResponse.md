# DeviceCapabilitiesResponse


## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**capabilities** | [**List[DeviceCapability]**](DeviceCapability.md) | One entry per capability. An entry is omitted entirely if your org&#39;s plan doesn&#39;t include that capability, or if the device&#39;s platform doesn&#39;t support it. | 

## Example

```python
from okta.models.device_capabilities_response import DeviceCapabilitiesResponse

# TODO update the JSON string below
json = "{}"
# create an instance of DeviceCapabilitiesResponse from a JSON string
device_capabilities_response_instance = DeviceCapabilitiesResponse.from_json(json)
# print the JSON string representation of the object
print(DeviceCapabilitiesResponse.to_json())

# convert the object into a dict
device_capabilities_response_dict = device_capabilities_response_instance.to_dict()
# create an instance of DeviceCapabilitiesResponse from a dict
device_capabilities_response_from_dict = DeviceCapabilitiesResponse.from_dict(device_capabilities_response_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


