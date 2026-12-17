# AppConfigOffice365


## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**assignable_to_role** | **bool** | Indicates that administrative roles in Office 365 can be assigned to a group | 

## Example

```python
from okta.models.app_config_office365 import AppConfigOffice365

# TODO update the JSON string below
json = "{}"
# create an instance of AppConfigOffice365 from a JSON string
app_config_office365_instance = AppConfigOffice365.from_json(json)
# print the JSON string representation of the object
print(AppConfigOffice365.to_json())

# convert the object into a dict
app_config_office365_dict = app_config_office365_instance.to_dict()
# create an instance of AppConfigOffice365 from a dict
app_config_office365_from_dict = AppConfigOffice365.from_dict(app_config_office365_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


