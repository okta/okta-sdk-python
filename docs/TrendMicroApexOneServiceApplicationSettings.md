# TrendMicroApexOneServiceApplicationSettings


## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**account_reconciliation_enabled** | **bool** | &lt;x-lifecycle-container&gt;&lt;x-lifecycle class&#x3D;\&quot;ea\&quot;&gt;&lt;/x-lifecycle&gt;&lt;/x-lifecycle-container&gt;Indicates if account reconciliation is enabled for the app | [optional] [readonly] 
**em_opt_in_status** | **str** | The entitlement management opt-in status for the app | [optional] [readonly] 
**identity_store_id** | **str** | Identifies an additional identity store app, if your app supports it. The &#x60;identityStoreId&#x60; value must be a valid identity store app ID. This identity store app must be created in the same org as your app. | [optional] 
**implicit_assignment** | **bool** | Controls whether Okta automatically assigns users to the app based on the user&#39;s role or group membership. | [optional] 
**import_unmanaged_accounts_enabled** | **bool** | &lt;x-lifecycle-container&gt;&lt;x-lifecycle class&#x3D;\&quot;ea\&quot;&gt;&lt;/x-lifecycle&gt;&lt;/x-lifecycle-container&gt;Indicates if the app imports deactivated and incomplete accounts. | [optional] [readonly] 
**inline_hook_id** | **str** | Identifier of an inline hook. Inline hooks are outbound calls from Okta to your own custom code, triggered at specific points in Okta process flows. They allow you to integrate custom functionality into those flows. See [Inline hooks](/openapi/okta-management/management/tags/inlinehook/). | [optional] 
**notes** | [**ApplicationSettingsNotes**](ApplicationSettingsNotes.md) |  | [optional] 
**notifications** | [**ApplicationSettingsNotifications**](ApplicationSettingsNotifications.md) |  | [optional] 
**app** | [**TrendMicroApexOneServiceApplicationSettingsApplication**](TrendMicroApexOneServiceApplicationSettingsApplication.md) |  | 
**sign_on** | [**OINSaml20ApplicationSettingsSignOn**](OINSaml20ApplicationSettingsSignOn.md) |  | [optional] 

## Example

```python
from okta.models.trend_micro_apex_one_service_application_settings import TrendMicroApexOneServiceApplicationSettings

# TODO update the JSON string below
json = "{}"
# create an instance of TrendMicroApexOneServiceApplicationSettings from a JSON string
trend_micro_apex_one_service_application_settings_instance = TrendMicroApexOneServiceApplicationSettings.from_json(json)
# print the JSON string representation of the object
print(TrendMicroApexOneServiceApplicationSettings.to_json())

# convert the object into a dict
trend_micro_apex_one_service_application_settings_dict = trend_micro_apex_one_service_application_settings_instance.to_dict()
# create an instance of TrendMicroApexOneServiceApplicationSettings from a dict
trend_micro_apex_one_service_application_settings_from_dict = TrendMicroApexOneServiceApplicationSettings.from_dict(trend_micro_apex_one_service_application_settings_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


