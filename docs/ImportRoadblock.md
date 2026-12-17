# ImportRoadblock

A safeguard that paused user imports because an import would unassign an unusually large share of users

## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**affected_apps** | [**List[ImportRoadblockAffectedApp]**](ImportRoadblockAffectedApp.md) | The apps whose assignments the import would remove, each checked against its own app-level threshold. Only returned for app-level roadblocks (&#x60;type&#x60; is &#x60;GROUP_DELETE&#x60; or &#x60;GROUP_UPDATE&#x60; and the threshold crossed is an app-level one).  These are the apps that lose assignments, not the app instance whose import triggered the roadblock (&#x60;appInstanceId&#x60;). For example, deleting a group in an Active Directory source removes the assignments that the group grants to other apps. | [optional] [readonly] 
**app_instance_id** | **str** | ID of the app instance whose import triggered the roadblock (the import source) | [readonly] 
**app_instance_label** | **str** | Label of the app instance | [optional] [readonly] 
**app_name** | **str** | Key name of the app, for example, &#x60;active_directory&#x60; | [optional] [readonly] 
**assignments** | **int** | Number of app assignments in the org used as the denominator for &#x60;unassignmentPercentage&#x60;. Only returned for org-level roadblocks. | [optional] [readonly] 
**created** | **datetime** | Timestamp when the roadblock was created | [readonly] 
**entitlement_changes** | [**ImportRoadblockEntitlementChanges**](ImportRoadblockEntitlementChanges.md) |  | [optional] 
**entitlement_settings** | [**ImportRoadblockEntitlementSettings**](ImportRoadblockEntitlementSettings.md) |  | [optional] 
**id** | **str** | Unique identifier for the roadblock | [readonly] 
**pause_scope** | **str** | Indicates which user imports the roadblock pauses:  * &#x60;ORG&#x60;: Every user import in the org is paused. * &#x60;APP_INSTANCE&#x60;: Only the user imports of this app instance are paused. | [readonly] 
**reason** | **str** | A human-readable message that describes why the roadblock was created, in the org&#39;s language. Use it for display only. Don&#39;t parse it; use &#x60;type&#x60; and the count fields instead. | [optional] [readonly] 
**status** | **str** | Status of the roadblock | [readonly] 
**type** | **str** | The safeguard that triggered the roadblock | [readonly] 
**unassignment_percentage** | **float** | The share of app assignments in the org that the import would remove (&#x60;unassignments&#x60; / &#x60;assignments&#x60; × 100). Only returned for org-level roadblocks. | [optional] [readonly] 
**unassignments** | **int** | Number of app assignments in the org that the import would remove. Only returned for org-level roadblocks (&#x60;pauseScope&#x60; is &#x60;ORG&#x60; and &#x60;type&#x60; is &#x60;USER_DELETE&#x60;, &#x60;GROUP_DELETE&#x60;, or &#x60;GROUP_UPDATE&#x60;). | [optional] [readonly] 

## Example

```python
from okta.models.import_roadblock import ImportRoadblock

# TODO update the JSON string below
json = "{}"
# create an instance of ImportRoadblock from a JSON string
import_roadblock_instance = ImportRoadblock.from_json(json)
# print the JSON string representation of the object
print(ImportRoadblock.to_json())

# convert the object into a dict
import_roadblock_dict = import_roadblock_instance.to_dict()
# create an instance of ImportRoadblock from a dict
import_roadblock_from_dict = ImportRoadblock.from_dict(import_roadblock_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


