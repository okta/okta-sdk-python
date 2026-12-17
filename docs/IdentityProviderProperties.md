# IdentityProviderProperties

The properties in the IdP `properties` object vary depending on the IdP type

## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**aal_value** | **str** | The [authentication assurance level](https://developers.login.gov/oidc/#aal-values) (AAL) value for the Login.gov IdP. See [Add a Login.gov IdP](https://developer.okta.com/docs/guides/add-logingov-idp/). Applies to &#x60;LOGINGOV&#x60; and &#x60;LOGINGOV_SANDBOX&#x60; IdP types. | [optional] 
**additional_amr** | **List[str]** | The additional Assurance Methods References (AMR) values for Smart Card IdPs. Applies to &#x60;X509&#x60; IdP type. | [optional] 
**allow_dynamic_user_matching** | **bool** | Enables authenticated users to enroll a Smart Card if the users can&#39;t be identified using the configured &#x60;matchAttribute&#x60;. Applies to &#x60;X509&#x60; IdP type.  &gt; **Note:** Enrollment requires a PIN if the Smart Card is PIN-protected. And enrollment is also blocked if the X.509 certificate contains restricted attributes (&#x60;login&#x60;, &#x60;email&#x60;, &#x60;secondEmail&#x60;, and configured attributes that are used in multiple identifiers). | [optional] [default to False]
**allow_user_updates** | **bool** | Enables attribute synchronization from the X.509 certificate to the user&#39;s Okta profile. If it&#39;s set to &#x60;true&#x60;, Okta overwrites user profile attributes with values found in the X.509 certificate. Applies to &#x60;X509&#x60; IdP type.  &gt; **Note:** Some attributes are restricted and won&#39;t be updated, including &#x60;login&#x60;, &#x60;email&#x60;, &#x60;secondEmail&#x60;, and configured attributes that are used in multiple identifiers. | [optional] [default to False]
**ial_value** | **str** | The [type of identity verification](https://developers.login.gov/oidc/#ial-values) (IAL) value for the Login.gov IdP. See [Add a Login.gov IdP](https://developer.okta.com/docs/guides/add-logingov-idp/). Applies to &#x60;LOGINGOV&#x60; and &#x60;LOGINGOV_SANDBOX&#x60; IdP types. | [optional] 
**idv_metadata** | [**IdvMetadata**](IdvMetadata.md) |  | [optional] 
**inquiry_template_id** | **str** | The ID of the inquiry template from your Persona dashboard. The inquiry template always starts with &#x60;itmpl&#x60;. Applies to the legacy &#x60;IDV_PERSONA&#x60; IdP type. | [optional] 
**policy_bindings** | [**List[IdentityProviderPolicyBinding]**](IdentityProviderPolicyBinding.md) | &lt;x-lifecycle-container&gt;&lt;x-lifecycle class&#x3D;\&quot;ea\&quot;&gt;&lt;/x-lifecycle&gt;&lt;/x-lifecycle-container&gt;Maps certificate policy object identifiers (OIDs) to Authentication Method Reference (AMR) values for Smart Card IdPs. When a user signs in with a certificate whose certificate policies extension contains a mapped OID, Okta includes the mapped AMR values when it evaluates the app sign-in policy. This only applies to the &#x60;X509&#x60; IdP type.  When a binding matches, Okta uses &#x60;sc&#x60; and the matched AMR values instead of &#x60;additionalAmr&#x60;. When no binding matches, Okta uses &#x60;additionalAmr&#x60;.  Each &#x60;identifier&#x60; must be unique. You can define at most five bindings. | [optional] 

## Example

```python
from okta.models.identity_provider_properties import IdentityProviderProperties

# TODO update the JSON string below
json = "{}"
# create an instance of IdentityProviderProperties from a JSON string
identity_provider_properties_instance = IdentityProviderProperties.from_json(json)
# print the JSON string representation of the object
print(IdentityProviderProperties.to_json())

# convert the object into a dict
identity_provider_properties_dict = identity_provider_properties_instance.to_dict()
# create an instance of IdentityProviderProperties from a dict
identity_provider_properties_from_dict = IdentityProviderProperties.from_dict(identity_provider_properties_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


