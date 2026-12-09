# ImportRoadblockEntitlementThreshold

An entitlement roadblock threshold. For `percentageThreshold` the values are percentages of users; for `absoluteThreshold` they're numbers of users.

## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**enabled** | **bool** | Indicates whether this threshold is enforced | [optional] 
**org_default** | **float** | The org-level default for this threshold | [optional] 
**value** | **float** | The threshold set for the app instance. &#x60;-1&#x60; means the app instance uses &#x60;orgDefault&#x60;. | [optional] 

## Example

```python
from okta.models.import_roadblock_entitlement_threshold import ImportRoadblockEntitlementThreshold

# TODO update the JSON string below
json = "{}"
# create an instance of ImportRoadblockEntitlementThreshold from a JSON string
import_roadblock_entitlement_threshold_instance = ImportRoadblockEntitlementThreshold.from_json(json)
# print the JSON string representation of the object
print(ImportRoadblockEntitlementThreshold.to_json())

# convert the object into a dict
import_roadblock_entitlement_threshold_dict = import_roadblock_entitlement_threshold_instance.to_dict()
# create an instance of ImportRoadblockEntitlementThreshold from a dict
import_roadblock_entitlement_threshold_from_dict = ImportRoadblockEntitlementThreshold.from_dict(import_roadblock_entitlement_threshold_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


