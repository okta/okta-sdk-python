# DeviceSessionFactor


## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**display_name** | **str** | The human-readable authenticator name that&#39;s displayed.  There are three places where the display name can be retrieved from, which are evaluated in a priority order. 1. The display name is retrieved from the org&#39;s configured authenticator name. 2. The display name is retrieved from the authenticator catalog default. 3. For legacy verifications with no authenticator key, the display name is retrieved from the enrollment&#39;s own display name.  The display name is omitted only when all three are absent. | [optional] 
**key** | **str** | The authenticator key, &#x60;webauthn&#x60; or &#x60;okta_verify&#x60;, for example. This property is omitted for legacy verifications that carry no authenticator key. | [optional] 
**last_used_on** | **datetime** | Timestamp when this factor was last verified in the session | 
**type** | **str** | The authenticator method name, &#x60;password&#x60;, &#x60;signed_nonce&#x60;, &#x60;push&#x60;, or &#x60;otp&#x60;, for example | 

## Example

```python
from okta.models.device_session_factor import DeviceSessionFactor

# TODO update the JSON string below
json = "{}"
# create an instance of DeviceSessionFactor from a JSON string
device_session_factor_instance = DeviceSessionFactor.from_json(json)
# print the JSON string representation of the object
print(DeviceSessionFactor.to_json())

# convert the object into a dict
device_session_factor_dict = device_session_factor_instance.to_dict()
# create an instance of DeviceSessionFactor from a dict
device_session_factor_from_dict = DeviceSessionFactor.from_dict(device_session_factor_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


