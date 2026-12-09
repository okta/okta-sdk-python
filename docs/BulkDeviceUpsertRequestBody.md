# BulkDeviceUpsertRequestBody


## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**profiles** | [**List[BulkDeviceUpsertRequestBodyProfilesInner]**](BulkDeviceUpsertRequestBodyProfilesInner.md) | Array of device profiles to be uploaded | [optional] 

## Example

```python
from okta.models.bulk_device_upsert_request_body import BulkDeviceUpsertRequestBody

# TODO update the JSON string below
json = "{}"
# create an instance of BulkDeviceUpsertRequestBody from a JSON string
bulk_device_upsert_request_body_instance = BulkDeviceUpsertRequestBody.from_json(json)
# print the JSON string representation of the object
print(BulkDeviceUpsertRequestBody.to_json())

# convert the object into a dict
bulk_device_upsert_request_body_dict = bulk_device_upsert_request_body_instance.to_dict()
# create an instance of BulkDeviceUpsertRequestBody from a dict
bulk_device_upsert_request_body_from_dict = BulkDeviceUpsertRequestBody.from_dict(bulk_device_upsert_request_body_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


