# ProximityProvider


## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**authenticator_characteristics** | [**ProximityProviderAuthenticatorCharacteristics**](ProximityProviderAuthenticatorCharacteristics.md) |  | [optional] 
**id** | **str** | Unique key for the proximity provider | [optional] [readonly] 
**name** | **str** | Display name of the proximity provider | [optional] [readonly] 

## Example

```python
from okta.models.proximity_provider import ProximityProvider

# TODO update the JSON string below
json = "{}"
# create an instance of ProximityProvider from a JSON string
proximity_provider_instance = ProximityProvider.from_json(json)
# print the JSON string representation of the object
print(ProximityProvider.to_json())

# convert the object into a dict
proximity_provider_dict = proximity_provider_instance.to_dict()
# create an instance of ProximityProvider from a dict
proximity_provider_from_dict = ProximityProvider.from_dict(proximity_provider_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


