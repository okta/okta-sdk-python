# OktaManagedUserAccountForUpdate

Request body for updating an Okta managed user account

## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**description** | **str** | The description of the Okta managed user account | [optional] 
**name** | **str** | The user-defined name for the Okta managed user account | [optional] 
**owner_group_ids** | **List[str]** | A list of IDs of the Okta groups who own the Okta managed user account | [optional] 
**owner_user_ids** | **List[str]** | A list of IDs of the Okta users who own the Okta managed user account | [optional] 

## Example

```python
from okta.models.okta_managed_user_account_for_update import OktaManagedUserAccountForUpdate

# TODO update the JSON string below
json = "{}"
# create an instance of OktaManagedUserAccountForUpdate from a JSON string
okta_managed_user_account_for_update_instance = OktaManagedUserAccountForUpdate.from_json(json)
# print the JSON string representation of the object
print(OktaManagedUserAccountForUpdate.to_json())

# convert the object into a dict
okta_managed_user_account_for_update_dict = okta_managed_user_account_for_update_instance.to_dict()
# create an instance of OktaManagedUserAccountForUpdate from a dict
okta_managed_user_account_for_update_from_dict = OktaManagedUserAccountForUpdate.from_dict(okta_managed_user_account_for_update_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


