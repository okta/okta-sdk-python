# AuthenticatorGroupMember

<x-lifecycle-container><x-lifecycle class=\"ea\"></x-lifecycle></x-lifecycle-container>An authenticator that's part of the authenticator group. Authenticators are identified by their authenticator `id`.

## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**id** | **str** | The authenticator &#x60;id&#x60; | 

## Example

```python
from okta.models.authenticator_group_member import AuthenticatorGroupMember

# TODO update the JSON string below
json = "{}"
# create an instance of AuthenticatorGroupMember from a JSON string
authenticator_group_member_instance = AuthenticatorGroupMember.from_json(json)
# print the JSON string representation of the object
print(AuthenticatorGroupMember.to_json())

# convert the object into a dict
authenticator_group_member_dict = authenticator_group_member_instance.to_dict()
# create an instance of AuthenticatorGroupMember from a dict
authenticator_group_member_from_dict = AuthenticatorGroupMember.from_dict(authenticator_group_member_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


