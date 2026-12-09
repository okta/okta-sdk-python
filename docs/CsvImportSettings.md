# CsvImportSettings

The CSV import settings of an app instance. Two column names are the same column if they are equal after Okta trims the ends, collapses each run of whitespace to one space, and ignores case. `Role  Code` and `role code` are the same column, but `RoleCode` isn't. `identityColumn`, `entitlementColumns[].column`, and `entitlementColumns[].displayColumn` each name a `headerColumns[].column` this way.

## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**entitlement_columns** | [**List[CsvImportSettingsEntitlementColumn]**](CsvImportSettingsEntitlementColumn.md) | The columns that carry entitlement values. The array is empty if there are none. | [optional] 
**header_columns** | [**List[CsvImportSettingsHeaderColumn]**](CsvImportSettingsHeaderColumn.md) | The header row of the CSV file, one entry per column, in file order. The array is empty for an app instance that has never been configured. | 
**identity_column** | **str** | The column that identifies each row. It sets the &#x60;externalId&#x60; of the imported app user and groups rows that belong to the same user. The value is &#x60;null&#x60; until the settings are first saved. You can change it until the app&#39;s first successful import. | 
**links** | [**CsvImportSettingsLinks**](CsvImportSettingsLinks.md) |  | [optional] 

## Example

```python
from okta.models.csv_import_settings import CsvImportSettings

# TODO update the JSON string below
json = "{}"
# create an instance of CsvImportSettings from a JSON string
csv_import_settings_instance = CsvImportSettings.from_json(json)
# print the JSON string representation of the object
print(CsvImportSettings.to_json())

# convert the object into a dict
csv_import_settings_dict = csv_import_settings_instance.to_dict()
# create an instance of CsvImportSettings from a dict
csv_import_settings_from_dict = CsvImportSettings.from_dict(csv_import_settings_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


