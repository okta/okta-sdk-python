# OSAccountWindows


## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**profile** | [**WindowsOSAccountProfile**](WindowsOSAccountProfile.md) |  | 

## Example

```python
from okta.models.os_account_windows import OSAccountWindows

# TODO update the JSON string below
json = "{}"
# create an instance of OSAccountWindows from a JSON string
os_account_windows_instance = OSAccountWindows.from_json(json)
# print the JSON string representation of the object
print(OSAccountWindows.to_json())

# convert the object into a dict
os_account_windows_dict = os_account_windows_instance.to_dict()
# create an instance of OSAccountWindows from a dict
os_account_windows_from_dict = OSAccountWindows.from_dict(os_account_windows_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


