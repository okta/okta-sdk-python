# CsvImportSettingsErrorCause


## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**error_summary** | **str** | A description of the problem | [optional] 
**location** | **str** | The field in the request that caused the error | [optional] 

## Example

```python
from okta.models.csv_import_settings_error_cause import CsvImportSettingsErrorCause

# TODO update the JSON string below
json = "{}"
# create an instance of CsvImportSettingsErrorCause from a JSON string
csv_import_settings_error_cause_instance = CsvImportSettingsErrorCause.from_json(json)
# print the JSON string representation of the object
print(CsvImportSettingsErrorCause.to_json())

# convert the object into a dict
csv_import_settings_error_cause_dict = csv_import_settings_error_cause_instance.to_dict()
# create an instance of CsvImportSettingsErrorCause from a dict
csv_import_settings_error_cause_from_dict = CsvImportSettingsErrorCause.from_dict(csv_import_settings_error_cause_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


