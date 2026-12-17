# DeviceRegistrationSecretResponse


## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**created** | **datetime** | Timestamp when the registration secret was created | [optional] [readonly] 
**description** | **str** | Admin-friendly label for this registration secret | [optional] 
**id** | **str** | Unique identifier for the registration secret (prefix &#x60;drs&#x60;) | [optional] [readonly] 
**last_updated** | **datetime** | Timestamp when the registration secret was last updated | [optional] [readonly] 
**max_registrations** | **int** | Maximum number of devices that can be pre-registered with this secret | [optional] 
**registration_count** | **int** | Number of pre-registration grants, &#x60;PENDING&#x60; or &#x60;CONSUMED&#x60;, that use this secret. Each grant uses one slot of &#x60;maxRegistrations&#x60;. A slot is used when a grant is created and freed when the grant is deleted (for example, when its device is deleted) or re-issued with another secret, so the count can go down.  | [optional] [readonly] 
**status** | [**DeviceRegistrationSecretStatus**](DeviceRegistrationSecretStatus.md) |  | [optional] 

## Example

```python
from okta.models.device_registration_secret_response import DeviceRegistrationSecretResponse

# TODO update the JSON string below
json = "{}"
# create an instance of DeviceRegistrationSecretResponse from a JSON string
device_registration_secret_response_instance = DeviceRegistrationSecretResponse.from_json(json)
# print the JSON string representation of the object
print(DeviceRegistrationSecretResponse.to_json())

# convert the object into a dict
device_registration_secret_response_dict = device_registration_secret_response_instance.to_dict()
# create an instance of DeviceRegistrationSecretResponse from a dict
device_registration_secret_response_from_dict = DeviceRegistrationSecretResponse.from_dict(device_registration_secret_response_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


