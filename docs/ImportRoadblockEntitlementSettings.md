# ImportRoadblockEntitlementSettings

The entitlement safeguard settings of the app instance. Only returned for entitlement roadblocks (`ENTITLEMENT_VALUE_CHANGE` and `ENTITLEMENT_SCHEMA_CHANGE`).

## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**entitlement_roadblock** | [**ImportRoadblockEntitlementSettingsEntitlementRoadblock**](ImportRoadblockEntitlementSettingsEntitlementRoadblock.md) |  | [optional] 
**entitlement_schema_lock** | [**ImportRoadblockEntitlementSettingsEntitlementSchemaLock**](ImportRoadblockEntitlementSettingsEntitlementSchemaLock.md) |  | [optional] 

## Example

```python
from okta.models.import_roadblock_entitlement_settings import ImportRoadblockEntitlementSettings

# TODO update the JSON string below
json = "{}"
# create an instance of ImportRoadblockEntitlementSettings from a JSON string
import_roadblock_entitlement_settings_instance = ImportRoadblockEntitlementSettings.from_json(json)
# print the JSON string representation of the object
print(ImportRoadblockEntitlementSettings.to_json())

# convert the object into a dict
import_roadblock_entitlement_settings_dict = import_roadblock_entitlement_settings_instance.to_dict()
# create an instance of ImportRoadblockEntitlementSettings from a dict
import_roadblock_entitlement_settings_from_dict = ImportRoadblockEntitlementSettings.from_dict(import_roadblock_entitlement_settings_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


