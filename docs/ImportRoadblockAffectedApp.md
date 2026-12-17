# ImportRoadblockAffectedApp

An app whose assignments the import would remove

## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**app_instance_id** | **str** | ID of the app instance that would lose assignments | [optional] [readonly] 
**app_instance_label** | **str** | Label of the app instance that would lose assignments | [optional] [readonly] 
**assignments** | **int** | Number of assignments to this app used as the denominator for &#x60;unassignmentPercentage&#x60; | [optional] [readonly] 
**threshold** | **int** | The app-level percentage threshold that this app crossed | [optional] [readonly] 
**unassignment_percentage** | **float** | The share of assignments to this app that the import would remove (&#x60;unassignments&#x60; / &#x60;assignments&#x60; × 100) | [optional] [readonly] 
**unassignments** | **int** | Number of assignments to this app that the import would remove | [optional] [readonly] 

## Example

```python
from okta.models.import_roadblock_affected_app import ImportRoadblockAffectedApp

# TODO update the JSON string below
json = "{}"
# create an instance of ImportRoadblockAffectedApp from a JSON string
import_roadblock_affected_app_instance = ImportRoadblockAffectedApp.from_json(json)
# print the JSON string representation of the object
print(ImportRoadblockAffectedApp.to_json())

# convert the object into a dict
import_roadblock_affected_app_dict = import_roadblock_affected_app_instance.to_dict()
# create an instance of ImportRoadblockAffectedApp from a dict
import_roadblock_affected_app_from_dict = ImportRoadblockAffectedApp.from_dict(import_roadblock_affected_app_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


