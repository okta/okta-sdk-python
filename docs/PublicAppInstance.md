# PublicAppInstance

App instance list item returned by /search endpoint.

## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**accessibility** | [**ApplicationAccessibility**](ApplicationAccessibility.md) |  | [optional] 
**authentication_pipeline** | **str** | &lt;x-lifecycle-container&gt;&lt;x-lifecycle class&#x3D;\&quot;ea\&quot;&gt;&lt;/x-lifecycle&gt;&lt;/x-lifecycle-container&gt;Specifies which authentication pipeline the app operates within. &#x60;ORG_DEFAULT&#x60; uses the org&#39;s configured pipeline (Identity Engine on an OIE org, Classic Engine on a Classic org). &#x60;CLASSIC&#x60; pins the app to the Classic auth pipeline regardless of the org&#39;s engine.  This field is optional. When omitted, the app behaves as &#x60;ORG_DEFAULT&#x60;. Existing apps created before this field was introduced are treated as &#x60;ORG_DEFAULT&#x60;.  &gt; **Note:** On Identity Engine orgs, to encourage Identity Engine pipeline adoption, you can&#39;t set &#x60;CLASSIC&#x60; when creating a new app. However, you can set &#x60;CLASSIC&#x60; on an existing app. | [optional] [default to 'ORG_DEFAULT']
**created** | **datetime** | Timestamp when the application object was created | [optional] [readonly] 
**express_configuration** | [**ApplicationExpressConfiguration**](ApplicationExpressConfiguration.md) |  | [optional] 
**features** | **List[str]** | Enabled app features. Examples include &#x60;SSO&#x60; (single sign-on), &#x60;IMPORT_NEW_USERS&#x60; (create or link users in Okta from the app), and &#x60;PUSH_NEW_USERS&#x60; (create or link users in the app on assignment). These examples aren&#39;t exhaustive.  &gt; **Note:** See [Application Features](/openapi/okta-management/management/tags/applicationfeatures/) for app provisioning features.  | [optional] [readonly] 
**id** | **str** | Unique ID for the app instance | [optional] [readonly] 
**label** | **str** | User-defined display name for app | 
**last_updated** | **datetime** | Timestamp when the application object was last updated | [optional] [readonly] 
**licensing** | [**ApplicationLicensing**](ApplicationLicensing.md) |  | [optional] 
**orn** | **str** | The Okta resource name (ORN) for the current app instance | [optional] [readonly] 
**profile** | **Dict[str, object]** | Contains any valid JSON schema for specifying properties that can be referenced from a request (only available to OAuth 2.0 client apps). For example, add an app manager contact email address or define an allowlist of groups that you can then reference using the Okta Expression Language &#x60;getFilteredGroups&#x60; function.  &gt; **Notes:** &gt; * &#x60;profile&#x60; isn&#39;t encrypted, so don&#39;t store sensitive data in it. &gt; * &#x60;profile&#x60; doesn&#39;t limit the level of nesting in the JSON schema you created, but there is a practical size limit. Okta recommends a JSON schema size of 1 MB or less for best performance. | [optional] 
**sign_on_mode** | [**ApplicationSignOnMode**](ApplicationSignOnMode.md) |  | 
**status** | [**ApplicationLifecycleStatus**](ApplicationLifecycleStatus.md) |  | [optional] 
**types** | [**List[AppInstanceSearchTypes]**](AppInstanceSearchTypes.md) | App type categorization tags used by the Apps list page facets. Values align with the [&#x60;/apps/types&#x60;](/openapi/okta-management/management/tags/application#tag/Application/operation/listAppTypeUsage) taxonomy (for example, &#x60;SAML&#x60;, &#x60;OIDC&#x60;, &#x60;PROVISIONING&#x60;, &#x60;UNIVERSAL_LOGOUT&#x60;). Multi-valued because an app can belong to several buckets.  | [optional] [readonly] 
**universal_logout** | [**ApplicationUniversalLogout**](ApplicationUniversalLogout.md) |  | [optional] 
**visibility** | [**ApplicationVisibility**](ApplicationVisibility.md) |  | [optional] 
**embedded** | [**ApplicationEmbedded**](ApplicationEmbedded.md) |  | [optional] 
**links** | [**ApplicationLinks**](ApplicationLinks.md) |  | [optional] 

## Example

```python
from okta.models.public_app_instance import PublicAppInstance

# TODO update the JSON string below
json = "{}"
# create an instance of PublicAppInstance from a JSON string
public_app_instance_instance = PublicAppInstance.from_json(json)
# print the JSON string representation of the object
print(PublicAppInstance.to_json())

# convert the object into a dict
public_app_instance_dict = public_app_instance_instance.to_dict()
# create an instance of PublicAppInstance from a dict
public_app_instance_from_dict = PublicAppInstance.from_dict(public_app_instance_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


