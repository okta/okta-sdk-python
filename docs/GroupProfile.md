# GroupProfile


## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**description** | **str** | Description of the Windows group | [optional] 
**name** | **str** | Name of the Windows group | [optional] 
**dn** | **str** | The distinguished name of the Windows group | [optional] 
**external_id** | **str** | Base-64 encoded GUID (&#x60;objectGUID&#x60;) of the Windows group | [optional] 
**sam_account_name** | **str** | Pre-Windows 2000 name of the Windows group | [optional] 
**windows_domain_qualified_name** | **str** | Fully qualified name of the Windows group | [optional] 

## Example

```python
from okta.models.group_profile import GroupProfile

# TODO update the JSON string below
json = "{}"
# create an instance of GroupProfile from a JSON string
group_profile_instance = GroupProfile.from_json(json)
# print the JSON string representation of the object
print(GroupProfile.to_json())

# convert the object into a dict
group_profile_dict = group_profile_instance.to_dict()
# create an instance of GroupProfile from a dict
group_profile_from_dict = GroupProfile.from_dict(group_profile_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


