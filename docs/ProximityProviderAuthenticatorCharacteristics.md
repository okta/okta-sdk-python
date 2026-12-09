# ProximityProviderAuthenticatorCharacteristics

The security characteristics of the proximity provider

## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**hardware_protected** | **bool** | Indicates if this provider adds the hardware-protected authenticator characteristic. The hardware-protected characteristic means that authenticators require a physical device to authenticate. | [optional] [readonly] 

## Example

```python
from okta.models.proximity_provider_authenticator_characteristics import ProximityProviderAuthenticatorCharacteristics

# TODO update the JSON string below
json = "{}"
# create an instance of ProximityProviderAuthenticatorCharacteristics from a JSON string
proximity_provider_authenticator_characteristics_instance = ProximityProviderAuthenticatorCharacteristics.from_json(json)
# print the JSON string representation of the object
print(ProximityProviderAuthenticatorCharacteristics.to_json())

# convert the object into a dict
proximity_provider_authenticator_characteristics_dict = proximity_provider_authenticator_characteristics_instance.to_dict()
# create an instance of ProximityProviderAuthenticatorCharacteristics from a dict
proximity_provider_authenticator_characteristics_from_dict = ProximityProviderAuthenticatorCharacteristics.from_dict(proximity_provider_authenticator_characteristics_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


