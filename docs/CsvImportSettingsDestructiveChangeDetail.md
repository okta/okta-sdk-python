# CsvImportSettingsDestructiveChangeDetail


## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**destructive_change_diff** | [**CsvImportSettingsDestructiveChangeDiff**](CsvImportSettingsDestructiveChangeDiff.md) |  | [optional] 

## Example

```python
from okta.models.csv_import_settings_destructive_change_detail import CsvImportSettingsDestructiveChangeDetail

# TODO update the JSON string below
json = "{}"
# create an instance of CsvImportSettingsDestructiveChangeDetail from a JSON string
csv_import_settings_destructive_change_detail_instance = CsvImportSettingsDestructiveChangeDetail.from_json(json)
# print the JSON string representation of the object
print(CsvImportSettingsDestructiveChangeDetail.to_json())

# convert the object into a dict
csv_import_settings_destructive_change_detail_dict = csv_import_settings_destructive_change_detail_instance.to_dict()
# create an instance of CsvImportSettingsDestructiveChangeDetail from a dict
csv_import_settings_destructive_change_detail_from_dict = CsvImportSettingsDestructiveChangeDetail.from_dict(csv_import_settings_destructive_change_detail_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


