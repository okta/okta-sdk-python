# CsvImportSettingsValidationError

The error response for a request with problems. It has the standard Okta error fields, and each entry in `errorCauses` also names the field that caused it.

## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**error_causes** | [**List[CsvImportSettingsErrorCause]**](CsvImportSettingsErrorCause.md) | One entry for each problem found. The array contains at most 25 entries. | [optional] 
**error_code** | **str** | An Okta code for this type of error | [optional] 
**error_id** | **str** | A unique identifier for this error. This can be used by Okta Support to help with troubleshooting. | [optional] 
**error_link** | **str** | An Okta code for this type of error | [optional] 
**error_summary** | **str** | A short description of what caused this error. Sometimes this contains dynamically-generated information about your specific error. | [optional] 

## Example

```python
from okta.models.csv_import_settings_validation_error import CsvImportSettingsValidationError

# TODO update the JSON string below
json = "{}"
# create an instance of CsvImportSettingsValidationError from a JSON string
csv_import_settings_validation_error_instance = CsvImportSettingsValidationError.from_json(json)
# print the JSON string representation of the object
print(CsvImportSettingsValidationError.to_json())

# convert the object into a dict
csv_import_settings_validation_error_dict = csv_import_settings_validation_error_instance.to_dict()
# create an instance of CsvImportSettingsValidationError from a dict
csv_import_settings_validation_error_from_dict = CsvImportSettingsValidationError.from_dict(csv_import_settings_validation_error_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


