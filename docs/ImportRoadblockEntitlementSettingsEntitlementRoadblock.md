# ImportRoadblockEntitlementSettingsEntitlementRoadblock

Thresholds that create a roadblock when an import changes the entitlements of too many users. A roadblock is created when any enabled threshold is crossed.

## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**enabled** | **bool** | Indicates whether the entitlement roadblock is enabled for the app instance | [optional] 
**percentage_threshold** | [**ImportRoadblockEntitlementThreshold**](ImportRoadblockEntitlementThreshold.md) |  | [optional] 
**absolute_threshold** | [**ImportRoadblockEntitlementThreshold**](ImportRoadblockEntitlementThreshold.md) |  | [optional] 
**baseline_captured** | **bool** | Indicates whether an entitlement baseline has been captured for the app instance. Changes are only measured against a baseline. | [optional] 

## Example

```python
from okta.models.import_roadblock_entitlement_settings_entitlement_roadblock import ImportRoadblockEntitlementSettingsEntitlementRoadblock

# TODO update the JSON string below
json = "{}"
# create an instance of ImportRoadblockEntitlementSettingsEntitlementRoadblock from a JSON string
import_roadblock_entitlement_settings_entitlement_roadblock_instance = ImportRoadblockEntitlementSettingsEntitlementRoadblock.from_json(json)
# print the JSON string representation of the object
print(ImportRoadblockEntitlementSettingsEntitlementRoadblock.to_json())

# convert the object into a dict
import_roadblock_entitlement_settings_entitlement_roadblock_dict = import_roadblock_entitlement_settings_entitlement_roadblock_instance.to_dict()
# create an instance of ImportRoadblockEntitlementSettingsEntitlementRoadblock from a dict
import_roadblock_entitlement_settings_entitlement_roadblock_from_dict = ImportRoadblockEntitlementSettingsEntitlementRoadblock.from_dict(import_roadblock_entitlement_settings_entitlement_roadblock_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


