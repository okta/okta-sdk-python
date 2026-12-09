# PrivilegedResourceFederationRevokeResponse

Result of an accepted federation revoke request

## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**privileged_resource_id** | **str** | ID of the privileged resource | [readonly] 

## Example

```python
from okta.models.privileged_resource_federation_revoke_response import PrivilegedResourceFederationRevokeResponse

# TODO update the JSON string below
json = "{}"
# create an instance of PrivilegedResourceFederationRevokeResponse from a JSON string
privileged_resource_federation_revoke_response_instance = PrivilegedResourceFederationRevokeResponse.from_json(json)
# print the JSON string representation of the object
print(PrivilegedResourceFederationRevokeResponse.to_json())

# convert the object into a dict
privileged_resource_federation_revoke_response_dict = privileged_resource_federation_revoke_response_instance.to_dict()
# create an instance of PrivilegedResourceFederationRevokeResponse from a dict
privileged_resource_federation_revoke_response_from_dict = PrivilegedResourceFederationRevokeResponse.from_dict(privileged_resource_federation_revoke_response_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


