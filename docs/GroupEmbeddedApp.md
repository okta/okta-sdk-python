# GroupEmbeddedApp

If the group is sourced from an app, this object contains information about that app

## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**id** | **str** | The ID of the app instance | [optional] 
**name** | **str** | The name of the app instance | [optional] 
**label** | **str** | The user-facing display name of the app instance | [optional] 
**sign_on_mode** | **str** | The configured sign-on mode for the app instance | [optional] 
**account_reconciliation_enabled** | **bool** | &lt;x-lifecycle-container&gt;&lt;x-lifecycle class&#x3D;\&quot;ea\&quot;&gt;&lt;/x-lifecycle&gt;&lt;/x-lifecycle-container&gt;Indicates if account reconciliation is enabled for the app instance | [optional] [readonly] 
**import_unmanaged_accounts_enabled** | **bool** | &lt;x-lifecycle-container&gt;&lt;x-lifecycle class&#x3D;\&quot;ea\&quot;&gt;&lt;/x-lifecycle&gt;&lt;/x-lifecycle-container&gt;Indicates if the app instance imports deactivated and incomplete accounts. | [optional] [readonly] 
**em_opt_in_status** | **str** | The entitlement management opt-in status for the app instance | [optional] [readonly] 

## Example

```python
from okta.models.group_embedded_app import GroupEmbeddedApp

# TODO update the JSON string below
json = "{}"
# create an instance of GroupEmbeddedApp from a JSON string
group_embedded_app_instance = GroupEmbeddedApp.from_json(json)
# print the JSON string representation of the object
print(GroupEmbeddedApp.to_json())

# convert the object into a dict
group_embedded_app_dict = group_embedded_app_instance.to_dict()
# create an instance of GroupEmbeddedApp from a dict
group_embedded_app_from_dict = GroupEmbeddedApp.from_dict(group_embedded_app_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


