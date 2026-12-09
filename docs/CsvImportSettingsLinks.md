# CsvImportSettingsLinks

Link relations for the CSV import settings, in the [JSON HAL](https://datatracker.ietf.org/doc/html/draft-kelly-json-hal-06) format. The property is absent until the settings are first saved. The `profileMapping` link points to the profile mapping that connects the CSV columns to the app user. Use it to map `source.<expressionName>` expressions to app user attributes.

## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**profile_mapping** | [**HrefObject**](HrefObject.md) |  | [optional] 

## Example

```python
from okta.models.csv_import_settings_links import CsvImportSettingsLinks

# TODO update the JSON string below
json = "{}"
# create an instance of CsvImportSettingsLinks from a JSON string
csv_import_settings_links_instance = CsvImportSettingsLinks.from_json(json)
# print the JSON string representation of the object
print(CsvImportSettingsLinks.to_json())

# convert the object into a dict
csv_import_settings_links_dict = csv_import_settings_links_instance.to_dict()
# create an instance of CsvImportSettingsLinks from a dict
csv_import_settings_links_from_dict = CsvImportSettingsLinks.from_dict(csv_import_settings_links_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


