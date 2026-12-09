# CsvImportSettingsHeaderColumn


## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**column** | **str** | The column name, exactly as it&#39;s spelled in the CSV file | 
**expression_name** | **str** | The name to use for this column in a profile mapping expression, as &#x60;source.&lt;expressionName&gt;&#x60;. Okta generates it from the column name and returns it in the response. Okta ignores the value if you send it in a request, so you can send back what you read. The expression name can differ from the column name. For example, &#x60;Full Name&#x60; becomes &#x60;Full_u0020Name&#x60;, &#x60;Cost.Center&#x60; becomes &#x60;Cost_u002ECenter&#x60;, and &#x60;2ndManager&#x60; becomes &#x60;p2ndManager&#x60;. Use the value from the response in your mapping expressions. | [optional] [readonly] 

## Example

```python
from okta.models.csv_import_settings_header_column import CsvImportSettingsHeaderColumn

# TODO update the JSON string below
json = "{}"
# create an instance of CsvImportSettingsHeaderColumn from a JSON string
csv_import_settings_header_column_instance = CsvImportSettingsHeaderColumn.from_json(json)
# print the JSON string representation of the object
print(CsvImportSettingsHeaderColumn.to_json())

# convert the object into a dict
csv_import_settings_header_column_dict = csv_import_settings_header_column_instance.to_dict()
# create an instance of CsvImportSettingsHeaderColumn from a dict
csv_import_settings_header_column_from_dict = CsvImportSettingsHeaderColumn.from_dict(csv_import_settings_header_column_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


