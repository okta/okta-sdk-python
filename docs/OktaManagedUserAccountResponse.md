# OktaManagedUserAccountResponse

An Okta managed user account representing a Universal Directory user managed as a service account

## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**created** | **datetime** | Timestamp when the Okta managed user account was created | [optional] [readonly] 
**description** | **str** | The description of the Okta managed user account | [optional] 
**email** | **str** | The email address associated with the Okta user. This parameter is read-only, and it is derived from the Okta user profile. | [readonly] 
**id** | **str** | The UUID of the Okta managed user account | [readonly] 
**last_updated** | **datetime** | Timestamp when the Okta managed user account was last updated | [optional] [readonly] 
**name** | **str** | The user-defined name for the Okta managed user account | 
**okta_user_id** | **str** | The ID of the Okta user being managed as a service account | 
**owner_group_ids** | **List[str]** | A list of IDs of the Okta groups who own the Okta managed user account | [optional] 
**owner_user_ids** | **List[str]** | A list of IDs of the Okta users who own the Okta managed user account | [optional] 
**status** | [**ServiceAccountStatus**](ServiceAccountStatus.md) |  | [optional] 
**status_detail** | [**ServiceAccountStatusDetail**](ServiceAccountStatusDetail.md) |  | [optional] 
**username** | **str** | The username associated with the Okta user. This parameter is read-only, and it is derived from the Okta user profile. | [readonly] 

## Example

```python
from okta.models.okta_managed_user_account_response import OktaManagedUserAccountResponse

# TODO update the JSON string below
json = "{}"
# create an instance of OktaManagedUserAccountResponse from a JSON string
okta_managed_user_account_response_instance = OktaManagedUserAccountResponse.from_json(json)
# print the JSON string representation of the object
print(OktaManagedUserAccountResponse.to_json())

# convert the object into a dict
okta_managed_user_account_response_dict = okta_managed_user_account_response_instance.to_dict()
# create an instance of OktaManagedUserAccountResponse from a dict
okta_managed_user_account_response_from_dict = OktaManagedUserAccountResponse.from_dict(okta_managed_user_account_response_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


