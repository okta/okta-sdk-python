# SubmissionResponse


## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**api_service** | [**ApiService**](ApiService.md) |  | [optional] 
**app_contact_details** | [**List[SubmissionResponseAppContactDetailsInner]**](SubmissionResponseAppContactDetailsInner.md) | List of contact details for the app integration | [optional] 
**var_auth_settings** | [**AuthSettings**](AuthSettings.md) |  | [optional] 
**capabilities** | [**List[SubmissionCapabilityEnhanced]**](SubmissionCapabilityEnhanced.md) | List of capabilities supported by this integration with embedded protocol configurations | [optional] 
**case_last_updated** | **str** | The most recent date and time when a Salesforce case associated with the OIN integration was updated | [optional] [readonly] 
**config** | [**List[AppInstanceProperty]**](AppInstanceProperty.md) | List of org-level variables for the customer per-tenant configuration. For example, a &#x60;subdomain&#x60; variable can be used in the ACS URL: &#x60;https://${org.subdomain}.example.com/saml/login&#x60; | [optional] 
**default_logo** | **bool** | Indicates whether the app submission uses a default logo or a custom-uploaded logo: * If &#x60;true&#x60;: Uses the default Okta-provided placeholder logo. * If &#x60;false&#x60;: Uses a custom logo type other than the default logo.  | [optional] [default to False]
**description** | **str** | A general description of your application and the benefits provided to your customers | [optional] 
**global_token_revocation** | [**GlobalTokenRevocation**](GlobalTokenRevocation.md) |  | [optional] 
**id** | **str** | OIN integration ID | [optional] [readonly] 
**idv** | [**Idv**](Idv.md) |  | [optional] 
**is_non_functional_only_submission** | **bool** | Indicates whether the OIN integration submission update is limited to non-functional metadata fields, such as the app description, logo, or contact details. * If &#x60;true&#x60;: The submission modifies only non-functional metadata and does not change the functional configuration. * If &#x60;false&#x60;: The submission includes functional changes (such as SSO, provisioning, or capability updates) or is not classified as non-functional.  | [optional] [readonly] [default to False]
**last_published** | **str** | Timestamp when the OIN Integration was last published | [optional] [readonly] 
**last_updated** | **str** | Timestamp when the OIN integration instance was last updated | [optional] [readonly] 
**logo** | **str** | The URL to a custom app logo. This logo appears next to your app integration name in the OIN catalog. * For public OIN submissions, this property is required before you can submit your submission. You must first use the [Upload an OIN Integration logo](/openapi/okta-management/management/tags/youroinintegrations#tag/YourOinIntegrations/operation/uploadSubmissionLogo) request to obtain the logo URL before you can specify this value. You don&#39;t have to specify this value on creation (&#x60;POST /submission&#x60;), however, you must specify it in a subsequent submission update (&#x60;PUT /submission&#x60;). * For private Okta Integration Wizard (OIW) submissions, this property is optional. The default logo is used if you don&#39;t specify a custom app logo URL.  | [optional] 
**name** | **str** | The app integration name. This is the main title used for your integration in the OIN catalog. | [optional] 
**oin_features** | **str** | Type of feature supported by the OIN integration | [optional] [readonly] 
**provisioning** | [**ProvisioningDetails**](ProvisioningDetails.md) |  | [optional] 
**sso** | [**Sso**](Sso.md) |  | [optional] 
**status** | **str** | Status of the OIN integration submission | [optional] [readonly] 
**updated_by** | **str** | ID of the user who made the last update | [optional] [readonly] 
**use_cases** | **List[str]** | List of use cases that describe the integration&#39;s purpose in the OIN catalog. For example, use cases can indicate the type of functionality the integration provides, such as single sign-on, user provisioning, or lifecycle management. | [optional] 
**xaa** | [**Xaa**](Xaa.md) |  | [optional] 

## Example

```python
from okta.models.submission_response import SubmissionResponse

# TODO update the JSON string below
json = "{}"
# create an instance of SubmissionResponse from a JSON string
submission_response_instance = SubmissionResponse.from_json(json)
# print the JSON string representation of the object
print(SubmissionResponse.to_json())

# convert the object into a dict
submission_response_dict = submission_response_instance.to_dict()
# create an instance of SubmissionResponse from a dict
submission_response_from_dict = SubmissionResponse.from_dict(submission_response_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


