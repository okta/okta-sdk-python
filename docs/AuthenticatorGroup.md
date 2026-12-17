# AuthenticatorGroup

<x-lifecycle-container><x-lifecycle class=\"ea\"></x-lifecycle></x-lifecycle-container>A set (group) of authenticators that you can reference in authenticator enrollment policies. An authenticator group can only be referenced to a single authenticator enrollment policy.   An authenticator enrollment policy references the group to determine which authenticators users must enroll and which ones are optional for enrollment. For example, users must enroll two of the three authenticators in this authenticator group.

## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**authenticators** | [**List[AuthenticatorGroupMember]**](AuthenticatorGroupMember.md) | Authenticators that belong to the group | [optional] 
**created** | **datetime** | Timestamp of when the group was created | [optional] [readonly] 
**description** | **str** | A short description of the authenticator group | [optional] 
**id** | **str** | Unique identifier of the authenticator group | [optional] [readonly] 
**last_updated** | **datetime** | Timestamp of when the group was last modified | [optional] [readonly] 
**name** | **str** | Name of the authenticator group | 
**links** | [**AuthenticatorGroupLinks**](AuthenticatorGroupLinks.md) |  | [optional] 

## Example

```python
from okta.models.authenticator_group import AuthenticatorGroup

# TODO update the JSON string below
json = "{}"
# create an instance of AuthenticatorGroup from a JSON string
authenticator_group_instance = AuthenticatorGroup.from_json(json)
# print the JSON string representation of the object
print(AuthenticatorGroup.to_json())

# convert the object into a dict
authenticator_group_dict = authenticator_group_instance.to_dict()
# create an instance of AuthenticatorGroup from a dict
authenticator_group_from_dict = AuthenticatorGroup.from_dict(authenticator_group_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


