# WidgetConfiguration

<x-lifecycle-container><x-lifecycle class=\"oie\"></x-lifecycle></x-lifecycle-container>The Sign-In Widget configuration object containing branding, features, theme tokens, and other customization settings.

## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**brand_colors** | [**WidgetConfigurationBrandColors**](WidgetConfigurationBrandColors.md) |  | [optional] 
**brand_name** | **str** | Brand name displayed on the widget | [optional] 
**features** | [**WidgetConfigurationFeatures**](WidgetConfigurationFeatures.md) |  | [optional] 
**help_links** | [**WidgetConfigurationHelpLinks**](WidgetConfigurationHelpLinks.md) |  | [optional] 
**help_support_number** | **str** | Support phone number displayed on the widget | [optional] 
**i18n** | **Dict[str, Dict[str, str]]** | Internationalization overrides. Keys are locale codes (e.g. \&quot;en\&quot;, \&quot;ja\&quot;, \&quot;fr\&quot;), values are objects mapping i18n keys to string overrides. Override values can&#39;t contain &#x60;&lt;&#x60; or &#x60;&gt;&#x60; characters. | [optional] 
**language** | **str** | Language code for the widget | [optional] 
**logo** | **str** | URL for the logo displayed on the Sign-In Widget | [optional] 
**logo_text** | **str** | Alt text for the logo | [optional] 
**sign_out_link** | **str** | Custom sign-out URL | [optional] 
**theme** | [**WidgetConfigurationTheme**](WidgetConfigurationTheme.md) |  | [optional] 

## Example

```python
from okta.models.widget_configuration import WidgetConfiguration

# TODO update the JSON string below
json = "{}"
# create an instance of WidgetConfiguration from a JSON string
widget_configuration_instance = WidgetConfiguration.from_json(json)
# print the JSON string representation of the object
print(WidgetConfiguration.to_json())

# convert the object into a dict
widget_configuration_dict = widget_configuration_instance.to_dict()
# create an instance of WidgetConfiguration from a dict
widget_configuration_from_dict = WidgetConfiguration.from_dict(widget_configuration_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


