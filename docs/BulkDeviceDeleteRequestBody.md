# BulkDeviceDeleteRequestBody


## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**external_ids** | **List[str]** | Array of external IDs of devices that need to be deleted in Okta | [optional] 

## Example

```python
from okta.models.bulk_device_delete_request_body import BulkDeviceDeleteRequestBody

# TODO update the JSON string below
json = "{}"
# create an instance of BulkDeviceDeleteRequestBody from a JSON string
bulk_device_delete_request_body_instance = BulkDeviceDeleteRequestBody.from_json(json)
# print the JSON string representation of the object
print(BulkDeviceDeleteRequestBody.to_json())

# convert the object into a dict
bulk_device_delete_request_body_dict = bulk_device_delete_request_body_instance.to_dict()
# create an instance of BulkDeviceDeleteRequestBody from a dict
bulk_device_delete_request_body_from_dict = BulkDeviceDeleteRequestBody.from_dict(bulk_device_delete_request_body_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


