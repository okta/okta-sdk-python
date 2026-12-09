# ProximityProviderListInner


## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**type** | **str** | The proximity provider types that are supported in your org | [optional] [readonly] 

## Example

```python
from okta.models.proximity_provider_list_inner import ProximityProviderListInner

# TODO update the JSON string below
json = "{}"
# create an instance of ProximityProviderListInner from a JSON string
proximity_provider_list_inner_instance = ProximityProviderListInner.from_json(json)
# print the JSON string representation of the object
print(ProximityProviderListInner.to_json())

# convert the object into a dict
proximity_provider_list_inner_dict = proximity_provider_list_inner_instance.to_dict()
# create an instance of ProximityProviderListInner from a dict
proximity_provider_list_inner_from_dict = ProximityProviderListInner.from_dict(proximity_provider_list_inner_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


