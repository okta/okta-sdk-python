# BackwardsCompatibilityWindow

The testing backwards compatibility window for an OIN integration. These properties aren't returned for an app integration that is private or has no default version.

## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**backwards_compatibility_required** | [**BackwardsCompatibilityRequired**](BackwardsCompatibilityRequired.md) |  | [optional] 
**end_timestamp** | **datetime** | The end date of the default public version for the app integration. This date is available if a new version of the app integration is created after the default public version. This property isn&#39;t returned if no new version exists. | [optional] [readonly] 
**start_timestamp** | **datetime** | Creation date of the public default version for the app integration. Omitted when the app integration is private or has no default version. | [optional] [readonly] 

## Example

```python
from okta.models.backwards_compatibility_window import BackwardsCompatibilityWindow

# TODO update the JSON string below
json = "{}"
# create an instance of BackwardsCompatibilityWindow from a JSON string
backwards_compatibility_window_instance = BackwardsCompatibilityWindow.from_json(json)
# print the JSON string representation of the object
print(BackwardsCompatibilityWindow.to_json())

# convert the object into a dict
backwards_compatibility_window_dict = backwards_compatibility_window_instance.to_dict()
# create an instance of BackwardsCompatibilityWindow from a dict
backwards_compatibility_window_from_dict = BackwardsCompatibilityWindow.from_dict(backwards_compatibility_window_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


