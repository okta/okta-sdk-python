# CsvImportSettingsEntitlementColumn


## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**column** | **str** | The column that carries the entitlement values | 
**display_column** | **str** | A column that holds the human-readable label for each value. Values are paired with labels by position, using the same delimiter as the entitlement column. If it&#39;s omitted, or the cell has a different number of labels than values, each value in that cell is its own label. | [optional] 
**type_name** | **str** | The entitlement type name, for example &#x60;Roles&#x60; or &#x60;Licenses&#x60;. It can be any text from 1 to 512 characters. There is no fixed list of names. It&#39;s case-sensitive, so &#x60;Roles&#x60; and &#x60;roles&#x60; are two different types. It&#39;s stored as written, and unique among the entitlement columns. | 
**value_delimiter** | [**CsvImportSettingsValueDelimiter**](CsvImportSettingsValueDelimiter.md) |  | [optional] [default to CsvImportSettingsValueDelimiter.COMMA]

## Example

```python
from okta.models.csv_import_settings_entitlement_column import CsvImportSettingsEntitlementColumn

# TODO update the JSON string below
json = "{}"
# create an instance of CsvImportSettingsEntitlementColumn from a JSON string
csv_import_settings_entitlement_column_instance = CsvImportSettingsEntitlementColumn.from_json(json)
# print the JSON string representation of the object
print(CsvImportSettingsEntitlementColumn.to_json())

# convert the object into a dict
csv_import_settings_entitlement_column_dict = csv_import_settings_entitlement_column_instance.to_dict()
# create an instance of CsvImportSettingsEntitlementColumn from a dict
csv_import_settings_entitlement_column_from_dict = CsvImportSettingsEntitlementColumn.from_dict(csv_import_settings_entitlement_column_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


