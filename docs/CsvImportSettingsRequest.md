# CsvImportSettingsRequest

The CSV import settings to save. The request replaces the whole resource, so send every field. Two column names are the same column if they are equal after Okta trims the ends, collapses each run of whitespace to one space, and ignores case. `Role  Code` and `role code` are the same column, but `RoleCode` isn't. `identityColumn`, `entitlementColumns[].column`, and `entitlementColumns[].displayColumn` must each name a `headerColumns[].column` this way.

## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**entitlement_columns** | [**List[CsvImportSettingsEntitlementColumn]**](CsvImportSettingsEntitlementColumn.md) | The columns that carry entitlement values. The default is an empty array. It must be empty for an app instance that doesn&#39;t have entitlement management turned on. | [optional] [default to []]
**header_columns** | [**List[CsvImportSettingsHeaderColumn]**](CsvImportSettingsHeaderColumn.md) | The header row of the CSV file, one entry per column, in file order. A request must contain between 1 and 100 columns, and no two of them can be the same column. | 
**identity_column** | **str** | The column that identifies each row. It sets the &#x60;externalId&#x60; of the imported app user and groups rows that belong to the same user. It can&#39;t be &#x60;null&#x60; or blank. A &#x60;GET&#x60; request for an app instance that has never been configured returns &#x60;null&#x60; for this value, so choose a column before you send the settings back. You can change it until the app&#39;s first successful import. | 
**links** | [**CsvImportSettingsLinks**](CsvImportSettingsLinks.md) |  | [optional] 

## Example

```python
from okta.models.csv_import_settings_request import CsvImportSettingsRequest

# TODO update the JSON string below
json = "{}"
# create an instance of CsvImportSettingsRequest from a JSON string
csv_import_settings_request_instance = CsvImportSettingsRequest.from_json(json)
# print the JSON string representation of the object
print(CsvImportSettingsRequest.to_json())

# convert the object into a dict
csv_import_settings_request_dict = csv_import_settings_request_instance.to_dict()
# create an instance of CsvImportSettingsRequest from a dict
csv_import_settings_request_from_dict = CsvImportSettingsRequest.from_dict(csv_import_settings_request_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


