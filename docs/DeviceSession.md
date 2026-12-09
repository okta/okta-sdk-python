# DeviceSession


## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**factors** | [**List[DeviceSessionFactor]**](DeviceSessionFactor.md) | Authenticator methods that are verified in this session, with the most recently verified authenticator method first. This array always has at least one item. | 
**id** | **str** | The session&#39;s external identifier. The same value is recorded in the System Log as &#x60;authenticationContext.deviceSessionId&#x60;. Use that event to correlate this session with its events. | 
**user_id** | **str** | The unique identifier of the user that this session belongs to | 
**links** | [**DeviceSessionLinks**](DeviceSessionLinks.md) |  | [optional] 

## Example

```python
from okta.models.device_session import DeviceSession

# TODO update the JSON string below
json = "{}"
# create an instance of DeviceSession from a JSON string
device_session_instance = DeviceSession.from_json(json)
# print the JSON string representation of the object
print(DeviceSession.to_json())

# convert the object into a dict
device_session_dict = device_session_instance.to_dict()
# create an instance of DeviceSession from a dict
device_session_from_dict = DeviceSession.from_dict(device_session_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


