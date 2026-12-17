# ImportRoadblockEntitlementSettingsEntitlementSchemaLock

Lock on the entitlement schema of the app instance that prevents schema changes

## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**locked** | **bool** | Indicates whether the entitlement schema is locked | [optional] 
**locked_at** | **datetime** | Timestamp when the entitlement schema was locked | [optional] 
**locked_by** | **str** | ID of the user who locked the entitlement schema | [optional] 

## Example

```python
from okta.models.import_roadblock_entitlement_settings_entitlement_schema_lock import ImportRoadblockEntitlementSettingsEntitlementSchemaLock

# TODO update the JSON string below
json = "{}"
# create an instance of ImportRoadblockEntitlementSettingsEntitlementSchemaLock from a JSON string
import_roadblock_entitlement_settings_entitlement_schema_lock_instance = ImportRoadblockEntitlementSettingsEntitlementSchemaLock.from_json(json)
# print the JSON string representation of the object
print(ImportRoadblockEntitlementSettingsEntitlementSchemaLock.to_json())

# convert the object into a dict
import_roadblock_entitlement_settings_entitlement_schema_lock_dict = import_roadblock_entitlement_settings_entitlement_schema_lock_instance.to_dict()
# create an instance of ImportRoadblockEntitlementSettingsEntitlementSchemaLock from a dict
import_roadblock_entitlement_settings_entitlement_schema_lock_from_dict = ImportRoadblockEntitlementSettingsEntitlementSchemaLock.from_dict(import_roadblock_entitlement_settings_entitlement_schema_lock_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


