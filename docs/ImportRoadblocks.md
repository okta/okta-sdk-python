# ImportRoadblocks

The import roadblock state for your org

## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**import_job_suspended** | **bool** | Indicates whether any user import in the org is currently paused by a roadblock. When the request filters by &#x60;appInstanceId&#x60;, indicates whether that app instance&#39;s user imports are paused. | [optional] [readonly] 
**roadblocks** | [**List[ImportRoadblock]**](ImportRoadblock.md) | The import roadblocks that match the request | [optional] [readonly] 

## Example

```python
from okta.models.import_roadblocks import ImportRoadblocks

# TODO update the JSON string below
json = "{}"
# create an instance of ImportRoadblocks from a JSON string
import_roadblocks_instance = ImportRoadblocks.from_json(json)
# print the JSON string representation of the object
print(ImportRoadblocks.to_json())

# convert the object into a dict
import_roadblocks_dict = import_roadblocks_instance.to_dict()
# create an instance of ImportRoadblocks from a dict
import_roadblocks_from_dict = ImportRoadblocks.from_dict(import_roadblocks_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


