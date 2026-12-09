# OktaManagedUserAccountRequest

Request body for creating an Okta managed user account

## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**description** | **str** | The description of the Okta managed user account | [optional] 
**name** | **str** | The user-defined name for the Okta managed user account | 
**okta_user_id** | **str** | The ID of the Okta user to manage as a service account.  This must be an existing user in your Okta org. | 
**owner_group_ids** | **List[str]** | A list of IDs of the Okta groups who own the Okta managed user account | [optional] 
**owner_user_ids** | **List[str]** | A list of IDs of the Okta users who own the Okta managed user account | [optional] 

## Example

```python
from okta.models.okta_managed_user_account_request import OktaManagedUserAccountRequest

# TODO update the JSON string below
json = "{}"
# create an instance of OktaManagedUserAccountRequest from a JSON string
okta_managed_user_account_request_instance = OktaManagedUserAccountRequest.from_json(json)
# print the JSON string representation of the object
print(OktaManagedUserAccountRequest.to_json())

# convert the object into a dict
okta_managed_user_account_request_dict = okta_managed_user_account_request_instance.to_dict()
# create an instance of OktaManagedUserAccountRequest from a dict
okta_managed_user_account_request_from_dict = OktaManagedUserAccountRequest.from_dict(okta_managed_user_account_request_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


