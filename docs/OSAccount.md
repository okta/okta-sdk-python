# OSAccount


## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**created** | **datetime** | Timestamp when the OS account was created | [readonly] 
**device_id** | **str** | Unique identifier of the device this OS account belongs to | [readonly] 
**id** | **str** | Unique identifier for the OS account | [readonly] 
**last_seen_at** | **datetime** | Timestamp when the OS account was last seen | [optional] 
**last_updated** | **datetime** | Timestamp when the OS account was last updated | [readonly] 
**platform** | [**OSAccountPlatform**](OSAccountPlatform.md) |  | 
**resource_alternate_id** | **str** |  | [optional] [readonly] 
**resource_display_name** | [**OSAccountDisplayName**](OSAccountDisplayName.md) |  | [optional] 
**resource_id** | **str** | Alternate key for the &#x60;id&#x60; | [optional] [readonly] 
**resource_type** | **str** |  | [optional] [readonly] [default to 'DOSAccount']
**status** | **str** | Status of the OS account | 
**embedded** | [**OSAccountEmbedded**](OSAccountEmbedded.md) |  | [optional] 
**links** | [**OSAccountLinks**](OSAccountLinks.md) |  | 

## Example

```python
from okta.models.os_account import OSAccount

# TODO update the JSON string below
json = "{}"
# create an instance of OSAccount from a JSON string
os_account_instance = OSAccount.from_json(json)
# print the JSON string representation of the object
print(OSAccount.to_json())

# convert the object into a dict
os_account_dict = os_account_instance.to_dict()
# create an instance of OSAccount from a dict
os_account_from_dict = OSAccount.from_dict(os_account_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


