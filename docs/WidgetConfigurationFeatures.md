# WidgetConfigurationFeatures


## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**router** | **bool** |  | [optional] 
**security_image** | **bool** |  | [optional] 
**remember_me** | **bool** |  | [optional] 
**auto_push** | **bool** |  | [optional] 
**sms_recovery** | **bool** |  | [optional] 
**call_recovery** | **bool** |  | [optional] 
**email_recovery** | **bool** |  | [optional] 
**webauthn** | **bool** |  | [optional] 
**self_service_unlock** | **bool** |  | [optional] 
**multi_optional_factor_enroll** | **bool** |  | [optional] 
**device_fingerprinting** | **bool** |  | [optional] 
**hide_sign_out_link_in_mfa** | **bool** |  | [optional] 
**hide_back_to_sign_in_for_reset** | **bool** |  | [optional] 
**custom_expired_password** | **bool** |  | [optional] 
**registration** | **bool** |  | [optional] 
**idp_discovery** | **bool** |  | [optional] 
**passwordless_auth** | **bool** |  | [optional] 
**show_password_toggle_on_sign_in_page** | **bool** |  | [optional] 
**track_typing_pattern** | **bool** |  | [optional] 
**redirect_by_form_submit** | **bool** |  | [optional] 
**same_device_ov_enrollment_enabled** | **bool** |  | [optional] 
**use_device_fingerprint_for_security_image** | **bool** |  | [optional] 
**show_password_requirements_as_html_list** | **bool** |  | [optional] 
**mfa_only_flow** | **bool** |  | [optional] 

## Example

```python
from okta.models.widget_configuration_features import WidgetConfigurationFeatures

# TODO update the JSON string below
json = "{}"
# create an instance of WidgetConfigurationFeatures from a JSON string
widget_configuration_features_instance = WidgetConfigurationFeatures.from_json(json)
# print the JSON string representation of the object
print(WidgetConfigurationFeatures.to_json())

# convert the object into a dict
widget_configuration_features_dict = widget_configuration_features_instance.to_dict()
# create an instance of WidgetConfigurationFeatures from a dict
widget_configuration_features_from_dict = WidgetConfigurationFeatures.from_dict(widget_configuration_features_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


