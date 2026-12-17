# DeviceCapability


## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**capability** | **str** | Capability identifier | 
**reasons** | **List[str]** | List of possible reason codes for unmet preconditions. It&#39;s only present when the &#x60;status&#x60; is &#x60;NOT_READY&#x60;. | [optional] 
**status** | **str** | Readiness of the capability | 

## Example

```python
from okta.models.device_capability import DeviceCapability

# TODO update the JSON string below
json = "{}"
# create an instance of DeviceCapability from a JSON string
device_capability_instance = DeviceCapability.from_json(json)
# print the JSON string representation of the object
print(DeviceCapability.to_json())

# convert the object into a dict
device_capability_dict = device_capability_instance.to_dict()
# create an instance of DeviceCapability from a dict
device_capability_from_dict = DeviceCapability.from_dict(device_capability_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


