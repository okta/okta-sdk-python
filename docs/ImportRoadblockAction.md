# ImportRoadblockAction

An action to apply to the active import roadblock of an app instance

## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**action** | **str** | The action to apply:  * &#x60;RESTART&#x60;: Restarts the import that triggered the roadblock, bypassing the roadblock safeguard for that import. * &#x60;CANCEL&#x60;: Cancels the import that triggered the roadblock and resumes the user imports paused by that roadblock. The resumed imports run with the roadblock thresholds still enforced: no safeguard is skipped. | 
**app_instance_id** | **str** | ID of the app instance whose roadblock to act on | 

## Example

```python
from okta.models.import_roadblock_action import ImportRoadblockAction

# TODO update the JSON string below
json = "{}"
# create an instance of ImportRoadblockAction from a JSON string
import_roadblock_action_instance = ImportRoadblockAction.from_json(json)
# print the JSON string representation of the object
print(ImportRoadblockAction.to_json())

# convert the object into a dict
import_roadblock_action_dict = import_roadblock_action_instance.to_dict()
# create an instance of ImportRoadblockAction from a dict
import_roadblock_action_from_dict = ImportRoadblockAction.from_dict(import_roadblock_action_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


