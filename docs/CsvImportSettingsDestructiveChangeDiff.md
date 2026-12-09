# CsvImportSettingsDestructiveChangeDiff

The entitlement type names that the change adds, removes, and modifies. Renaming a type appears as one name in `removed` and one in `added`.

## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**added** | **List[str]** | Entitlement type names that the change adds | [optional] 
**modified** | **List[str]** | Entitlement type names that stay in the configuration, but whose &#x60;column&#x60;, &#x60;displayColumn&#x60;, or &#x60;valueDelimiter&#x60; the change alters. A modified type doesn&#39;t need confirmation on its own. The list is there so the caller sees the whole change when a removal or rename needs confirmation. | [optional] 
**removed** | **List[str]** | Entitlement type names that the change removes | [optional] 

## Example

```python
from okta.models.csv_import_settings_destructive_change_diff import CsvImportSettingsDestructiveChangeDiff

# TODO update the JSON string below
json = "{}"
# create an instance of CsvImportSettingsDestructiveChangeDiff from a JSON string
csv_import_settings_destructive_change_diff_instance = CsvImportSettingsDestructiveChangeDiff.from_json(json)
# print the JSON string representation of the object
print(CsvImportSettingsDestructiveChangeDiff.to_json())

# convert the object into a dict
csv_import_settings_destructive_change_diff_dict = csv_import_settings_destructive_change_diff_instance.to_dict()
# create an instance of CsvImportSettingsDestructiveChangeDiff from a dict
csv_import_settings_destructive_change_diff_from_dict = CsvImportSettingsDestructiveChangeDiff.from_dict(csv_import_settings_destructive_change_diff_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


