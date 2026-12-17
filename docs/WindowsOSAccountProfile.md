# WindowsOSAccountProfile


## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**directory_join_status** | **str** | Active Directory join status | [optional] 
**down_level_username** | **str** | Domain\\username format (down-level logon name) | [optional] 
**full_name** | **str** | Full name of the account user | [optional] 
**guid** | **str** | Globally Unique Identifier for the account | [optional] 
**management_status** | [**OSAccountManagementStatus**](OSAccountManagementStatus.md) |  | [optional] 
**qualified_username** | **str** | Fully qualified username | [optional] 
**screen_lock_type** | [**OSAccountScreenLockType**](OSAccountScreenLockType.md) |  | [optional] 
**security_id** | **str** | Windows Security Identifier (SID) | [optional] 
**type** | **str** | Profile type discriminator | [optional] 
**upn** | **str** | User principal name | [optional] 

## Example

```python
from okta.models.windows_os_account_profile import WindowsOSAccountProfile

# TODO update the JSON string below
json = "{}"
# create an instance of WindowsOSAccountProfile from a JSON string
windows_os_account_profile_instance = WindowsOSAccountProfile.from_json(json)
# print the JSON string representation of the object
print(WindowsOSAccountProfile.to_json())

# convert the object into a dict
windows_os_account_profile_dict = windows_os_account_profile_instance.to_dict()
# create an instance of WindowsOSAccountProfile from a dict
windows_os_account_profile_from_dict = WindowsOSAccountProfile.from_dict(windows_os_account_profile_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


