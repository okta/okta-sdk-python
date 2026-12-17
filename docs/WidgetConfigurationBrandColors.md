# WidgetConfigurationBrandColors

Brand color used to generate the widget's color palette

## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**primary_color** | **str** | Primary brand color (hex value, e.g. \&quot;#1662dd\&quot;) | [optional] 

## Example

```python
from okta.models.widget_configuration_brand_colors import WidgetConfigurationBrandColors

# TODO update the JSON string below
json = "{}"
# create an instance of WidgetConfigurationBrandColors from a JSON string
widget_configuration_brand_colors_instance = WidgetConfigurationBrandColors.from_json(json)
# print the JSON string representation of the object
print(WidgetConfigurationBrandColors.to_json())

# convert the object into a dict
widget_configuration_brand_colors_dict = widget_configuration_brand_colors_instance.to_dict()
# create an instance of WidgetConfigurationBrandColors from a dict
widget_configuration_brand_colors_from_dict = WidgetConfigurationBrandColors.from_dict(widget_configuration_brand_colors_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


