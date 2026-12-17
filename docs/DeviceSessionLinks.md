# DeviceSessionLinks


## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**user** | [**HrefObject**](HrefObject.md) |  | [optional] 

## Example

```python
from okta.models.device_session_links import DeviceSessionLinks

# TODO update the JSON string below
json = "{}"
# create an instance of DeviceSessionLinks from a JSON string
device_session_links_instance = DeviceSessionLinks.from_json(json)
# print the JSON string representation of the object
print(DeviceSessionLinks.to_json())

# convert the object into a dict
device_session_links_dict = device_session_links_instance.to_dict()
# create an instance of DeviceSessionLinks from a dict
device_session_links_from_dict = DeviceSessionLinks.from_dict(device_session_links_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


