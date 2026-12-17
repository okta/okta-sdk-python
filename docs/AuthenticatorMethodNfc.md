# AuthenticatorMethodNfc


## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**status** | [**LifecycleStatus**](LifecycleStatus.md) |  | [optional] 
**type** | [**AuthenticatorMethodType**](AuthenticatorMethodType.md) |  | [optional] 
**links** | [**LinksSelfAndLifecycle**](LinksSelfAndLifecycle.md) |  | [optional] 

## Example

```python
from okta.models.authenticator_method_nfc import AuthenticatorMethodNfc

# TODO update the JSON string below
json = "{}"
# create an instance of AuthenticatorMethodNfc from a JSON string
authenticator_method_nfc_instance = AuthenticatorMethodNfc.from_json(json)
# print the JSON string representation of the object
print(AuthenticatorMethodNfc.to_json())

# convert the object into a dict
authenticator_method_nfc_dict = authenticator_method_nfc_instance.to_dict()
# create an instance of AuthenticatorMethodNfc from a dict
authenticator_method_nfc_from_dict = AuthenticatorMethodNfc.from_dict(authenticator_method_nfc_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


