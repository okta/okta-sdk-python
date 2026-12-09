# IdentitySourceUserProfileForUpsertRequired


## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**email** | **str** | Email address of the user | 
**first_name** | **str** | First name of the user | [optional] 
**home_address** | **str** | Home address of the user | [optional] 
**last_name** | **str** | Last name of the user | [optional] 
**mobile_phone** | **str** | Mobile phone number of the user | [optional] 
**second_email** | **str** | Alternative email address of the user | [optional] 
**user_name** | **str** | Username of the user | 

## Example

```python
from okta.models.identity_source_user_profile_for_upsert_required import IdentitySourceUserProfileForUpsertRequired

# TODO update the JSON string below
json = "{}"
# create an instance of IdentitySourceUserProfileForUpsertRequired from a JSON string
identity_source_user_profile_for_upsert_required_instance = IdentitySourceUserProfileForUpsertRequired.from_json(json)
# print the JSON string representation of the object
print(IdentitySourceUserProfileForUpsertRequired.to_json())

# convert the object into a dict
identity_source_user_profile_for_upsert_required_dict = identity_source_user_profile_for_upsert_required_instance.to_dict()
# create an instance of IdentitySourceUserProfileForUpsertRequired from a dict
identity_source_user_profile_for_upsert_required_from_dict = IdentitySourceUserProfileForUpsertRequired.from_dict(identity_source_user_profile_for_upsert_required_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


