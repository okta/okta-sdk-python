# OSAccountDisplayName

Display name of the OS account

## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**sensitive** | **bool** | Indicates whether the associated value is Personal Identifiable Information (PII) and requires masking | [optional] [default to False]
**value** | **str** | Display name of the OS account | [optional] 

## Example

```python
from okta.models.os_account_display_name import OSAccountDisplayName

# TODO update the JSON string below
json = "{}"
# create an instance of OSAccountDisplayName from a JSON string
os_account_display_name_instance = OSAccountDisplayName.from_json(json)
# print the JSON string representation of the object
print(OSAccountDisplayName.to_json())

# convert the object into a dict
os_account_display_name_dict = os_account_display_name_instance.to_dict()
# create an instance of OSAccountDisplayName from a dict
os_account_display_name_from_dict = OSAccountDisplayName.from_dict(os_account_display_name_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


