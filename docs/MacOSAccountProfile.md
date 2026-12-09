# MacOSAccountProfile


## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**account_uuid** | **str** | Unique identifier for the macOS account | [optional] 
**full_name** | **str** | Full name of the account user | [optional] 
**management_status** | [**OSAccountManagementStatus**](OSAccountManagementStatus.md) |  | [optional] 
**screen_lock_type** | [**OSAccountScreenLockType**](OSAccountScreenLockType.md) |  | [optional] 
**type** | **str** | Profile type discriminator | [optional] 
**username** | **str** | Username of the account | [optional] 

## Example

```python
from okta.models.mac_os_account_profile import MacOSAccountProfile

# TODO update the JSON string below
json = "{}"
# create an instance of MacOSAccountProfile from a JSON string
mac_os_account_profile_instance = MacOSAccountProfile.from_json(json)
# print the JSON string representation of the object
print(MacOSAccountProfile.to_json())

# convert the object into a dict
mac_os_account_profile_dict = mac_os_account_profile_instance.to_dict()
# create an instance of MacOSAccountProfile from a dict
mac_os_account_profile_from_dict = MacOSAccountProfile.from_dict(mac_os_account_profile_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


