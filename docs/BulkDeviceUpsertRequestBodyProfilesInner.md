# BulkDeviceUpsertRequestBodyProfilesInner


## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**external_id** | **str** | The external ID of the device that needs to be created or updated in Okta | [optional] 
**profile** | [**IdentitySourceDeviceProfileForUpsert**](IdentitySourceDeviceProfileForUpsert.md) |  | [optional] 

## Example

```python
from okta.models.bulk_device_upsert_request_body_profiles_inner import BulkDeviceUpsertRequestBodyProfilesInner

# TODO update the JSON string below
json = "{}"
# create an instance of BulkDeviceUpsertRequestBodyProfilesInner from a JSON string
bulk_device_upsert_request_body_profiles_inner_instance = BulkDeviceUpsertRequestBodyProfilesInner.from_json(json)
# print the JSON string representation of the object
print(BulkDeviceUpsertRequestBodyProfilesInner.to_json())

# convert the object into a dict
bulk_device_upsert_request_body_profiles_inner_dict = bulk_device_upsert_request_body_profiles_inner_instance.to_dict()
# create an instance of BulkDeviceUpsertRequestBodyProfilesInner from a dict
bulk_device_upsert_request_body_profiles_inner_from_dict = BulkDeviceUpsertRequestBodyProfilesInner.from_dict(bulk_device_upsert_request_body_profiles_inner_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


