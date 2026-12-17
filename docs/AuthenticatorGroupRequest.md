# AuthenticatorGroupRequest

<x-lifecycle-container><x-lifecycle class=\"ea\"></x-lifecycle></x-lifecycle-container>Request body for creating or replacing an authenticator group. Uses the same properties as `AuthenticatorGroup`; read-only fields (`id`, `created`, `lastUpdated`, `_links`) are ignored in the request.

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
from okta.models.authenticator_group_request import AuthenticatorGroupRequest

# TODO update the JSON string below
json = "{}"
# create an instance of AuthenticatorGroupRequest from a JSON string
authenticator_group_request_instance = AuthenticatorGroupRequest.from_json(json)
# print the JSON string representation of the object
print(AuthenticatorGroupRequest.to_json())

# convert the object into a dict
authenticator_group_request_dict = authenticator_group_request_instance.to_dict()
# create an instance of AuthenticatorGroupRequest from a dict
authenticator_group_request_from_dict = AuthenticatorGroupRequest.from_dict(authenticator_group_request_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


