# IdentitySourceDeviceProfileForUpsert

Device profile attributes for upsert operations within an identity source session

## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**display_name** | **str** | Display name of the device | 
**platform** | [**DevicePlatform**](DevicePlatform.md) |  | 
**serial_number** | **str** | Serial number of the device | 

## Example

```python
from okta.models.identity_source_device_profile_for_upsert import IdentitySourceDeviceProfileForUpsert

# TODO update the JSON string below
json = "{}"
# create an instance of IdentitySourceDeviceProfileForUpsert from a JSON string
identity_source_device_profile_for_upsert_instance = IdentitySourceDeviceProfileForUpsert.from_json(json)
# print the JSON string representation of the object
print(IdentitySourceDeviceProfileForUpsert.to_json())

# convert the object into a dict
identity_source_device_profile_for_upsert_dict = identity_source_device_profile_for_upsert_instance.to_dict()
# create an instance of IdentitySourceDeviceProfileForUpsert from a dict
identity_source_device_profile_for_upsert_from_dict = IdentitySourceDeviceProfileForUpsert.from_dict(identity_source_device_profile_for_upsert_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


