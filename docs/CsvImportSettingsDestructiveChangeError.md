# CsvImportSettingsDestructiveChangeError


## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**error_causes** | [**List[ErrorCause]**](ErrorCause.md) |  | [optional] 
**error_code** | **str** | An Okta code for this type of error | [optional] 
**error_id** | **str** | A unique identifier for this error. This can be used by Okta Support to help with troubleshooting. | [optional] 
**error_link** | **str** | An Okta code for this type of error | [optional] 
**error_summary** | **str** | A short description of what caused this error. Sometimes this contains dynamically-generated information about your specific error. | [optional] 
**destructive_change_diff** | [**CsvImportSettingsDestructiveChangeDiff**](CsvImportSettingsDestructiveChangeDiff.md) |  | [optional] 

## Example

```python
from okta.models.csv_import_settings_destructive_change_error import CsvImportSettingsDestructiveChangeError

# TODO update the JSON string below
json = "{}"
# create an instance of CsvImportSettingsDestructiveChangeError from a JSON string
csv_import_settings_destructive_change_error_instance = CsvImportSettingsDestructiveChangeError.from_json(json)
# print the JSON string representation of the object
print(CsvImportSettingsDestructiveChangeError.to_json())

# convert the object into a dict
csv_import_settings_destructive_change_error_dict = csv_import_settings_destructive_change_error_instance.to_dict()
# create an instance of CsvImportSettingsDestructiveChangeError from a dict
csv_import_settings_destructive_change_error_from_dict = CsvImportSettingsDestructiveChangeError.from_dict(csv_import_settings_destructive_change_error_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


