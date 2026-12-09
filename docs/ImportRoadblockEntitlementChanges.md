# ImportRoadblockEntitlementChanges

The entitlement changes that the import would apply. Only returned for `ENTITLEMENT_VALUE_CHANGE` roadblocks.

## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**absolute_threshold** | **int** | The absolute threshold (number of users) in effect when the roadblock was created. Only returned when the absolute threshold is enabled. | [optional] 
**changed_users** | **int** | Number of users whose entitlements the import would change or remove (&#x60;modifiedUsers&#x60; + &#x60;deletedUsers&#x60;). Compared with &#x60;absoluteThreshold&#x60;. | [optional] 
**change_percentage** | **float** | The share of users whose entitlements the import would change or remove (&#x60;changedUsers&#x60; / &#x60;totalUsers&#x60; × 100). Compared with &#x60;percentageThreshold&#x60;. | [optional] 
**deleted_users** | **int** | Number of users whose entitlements the import would remove because they&#39;re no longer in the source | [optional] 
**modified_users** | **int** | Number of users whose entitlements the import would change | [optional] 
**percentage_threshold** | **float** | The percentage threshold in effect when the roadblock was created. Only returned when the percentage threshold is enabled. | [optional] 
**threshold_type** | **str** | The threshold that the import crossed. If both thresholds were crossed, &#x60;PERCENTAGE&#x60; is returned. | [optional] 
**total_users** | **int** | Number of users with entitlements before the import (the baseline). Used as the denominator for &#x60;changePercentage&#x60;. | [optional] 

## Example

```python
from okta.models.import_roadblock_entitlement_changes import ImportRoadblockEntitlementChanges

# TODO update the JSON string below
json = "{}"
# create an instance of ImportRoadblockEntitlementChanges from a JSON string
import_roadblock_entitlement_changes_instance = ImportRoadblockEntitlementChanges.from_json(json)
# print the JSON string representation of the object
print(ImportRoadblockEntitlementChanges.to_json())

# convert the object into a dict
import_roadblock_entitlement_changes_dict = import_roadblock_entitlement_changes_instance.to_dict()
# create an instance of ImportRoadblockEntitlementChanges from a dict
import_roadblock_entitlement_changes_from_dict = ImportRoadblockEntitlementChanges.from_dict(import_roadblock_entitlement_changes_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


