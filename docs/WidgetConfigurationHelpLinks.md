# WidgetConfigurationHelpLinks


## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**help** | **str** |  | [optional] 
**forgot_password** | **str** |  | [optional] 
**factor_page** | [**WidgetConfigurationHelpLinksFactorPage**](WidgetConfigurationHelpLinksFactorPage.md) |  | [optional] 
**unlock** | **str** |  | [optional] 
**custom** | [**List[WidgetConfigurationHelpLinksFactorPage]**](WidgetConfigurationHelpLinksFactorPage.md) |  | [optional] 

## Example

```python
from okta.models.widget_configuration_help_links import WidgetConfigurationHelpLinks

# TODO update the JSON string below
json = "{}"
# create an instance of WidgetConfigurationHelpLinks from a JSON string
widget_configuration_help_links_instance = WidgetConfigurationHelpLinks.from_json(json)
# print the JSON string representation of the object
print(WidgetConfigurationHelpLinks.to_json())

# convert the object into a dict
widget_configuration_help_links_dict = widget_configuration_help_links_instance.to_dict()
# create an instance of WidgetConfigurationHelpLinks from a dict
widget_configuration_help_links_from_dict = WidgetConfigurationHelpLinks.from_dict(widget_configuration_help_links_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


