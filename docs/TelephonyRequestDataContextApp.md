# TelephonyRequestDataContextApp

<x-lifecycle-container><x-lifecycle class=\"ea\"></x-lifecycle></x-lifecycle-container>Details about the app that the user signs in to.  This object is returned when OTP is triggered by a client-initiated sign-on to an OIDC or OAuth 2.0 app through Identity Engine. It's omitted when no OAuth 2.0 app is involved in the flow that triggers the OTP request, such as SAML, SWA, bookmark app sign-ins, MyAccount phone enrollment, or RADIUS enrollment. It's also omitted for all Classic Engine flows, which don't pass app context to the hook.  > **Note:** This object is part of the **Additional Telephony Inline Hook Payload Fields** feature, a [self-service Early Access (EA)](https://developer.okta.com/docs/concepts/feature-lifecycle-management/#self-service-features) feature. See [Manage Early Access and Beta features](https://help.okta.com/okta_help.htm?id=ext_secur_manage_ea_bata) to enable the feature.

## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**client_id** | **str** | The OAuth 2.0 client ID of the app that the user signs in to | [optional] 

## Example

```python
from okta.models.telephony_request_data_context_app import TelephonyRequestDataContextApp

# TODO update the JSON string below
json = "{}"
# create an instance of TelephonyRequestDataContextApp from a JSON string
telephony_request_data_context_app_instance = TelephonyRequestDataContextApp.from_json(json)
# print the JSON string representation of the object
print(TelephonyRequestDataContextApp.to_json())

# convert the object into a dict
telephony_request_data_context_app_dict = telephony_request_data_context_app_instance.to_dict()
# create an instance of TelephonyRequestDataContextApp from a dict
telephony_request_data_context_app_from_dict = TelephonyRequestDataContextApp.from_dict(telephony_request_data_context_app_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


