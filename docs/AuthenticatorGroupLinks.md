# AuthenticatorGroupLinks

<x-lifecycle-container><x-lifecycle class=\"ea\"></x-lifecycle></x-lifecycle-container>Hypertext application links (HAL) that are associated with an authenticator group

## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**var_self** | [**HrefObjectSelfLink**](HrefObjectSelfLink.md) |  | [optional] 

## Example

```python
from okta.models.authenticator_group_links import AuthenticatorGroupLinks

# TODO update the JSON string below
json = "{}"
# create an instance of AuthenticatorGroupLinks from a JSON string
authenticator_group_links_instance = AuthenticatorGroupLinks.from_json(json)
# print the JSON string representation of the object
print(AuthenticatorGroupLinks.to_json())

# convert the object into a dict
authenticator_group_links_dict = authenticator_group_links_instance.to_dict()
# create an instance of AuthenticatorGroupLinks from a dict
authenticator_group_links_from_dict = AuthenticatorGroupLinks.from_dict(authenticator_group_links_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


