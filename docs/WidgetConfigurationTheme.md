# WidgetConfigurationTheme


## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**tokens** | [**WidgetConfigurationThemeTokens**](WidgetConfigurationThemeTokens.md) |  | [optional] 

## Example

```python
from okta.models.widget_configuration_theme import WidgetConfigurationTheme

# TODO update the JSON string below
json = "{}"
# create an instance of WidgetConfigurationTheme from a JSON string
widget_configuration_theme_instance = WidgetConfigurationTheme.from_json(json)
# print the JSON string representation of the object
print(WidgetConfigurationTheme.to_json())

# convert the object into a dict
widget_configuration_theme_dict = widget_configuration_theme_instance.to_dict()
# create an instance of WidgetConfigurationTheme from a dict
widget_configuration_theme_from_dict = WidgetConfigurationTheme.from_dict(widget_configuration_theme_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


