# AuthorizationServer


## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**access_token_encrypted_response_algorithm** | [**AccessTokenKeyEncryptionAlgorithm**](AccessTokenKeyEncryptionAlgorithm.md) |  | [optional] 
**audiences** | **List[str]** | The recipients that the tokens are intended for. Each value is a valid &#x60;aud&#x60; claim for access tokens, but each access token is issued for a single audience. Use the &#x60;resource&#x60; parameter in a token or authorization request to select the audience that the token&#39;s &#x60;aud&#x60; claim is set to. If the token request doesn&#39;t specify a resource, the &#x60;aud&#x60; claim is the resource from the original authorization request, or the &#x60;defaultAudience&#x60; if that request didn&#39;t specify one. A maximum of 100 audience URLs are supported.  &gt; **Note:** Multiple audiences for custom authorization servers is a [self-service Early Access (EA)](https://developer.okta.com/docs/concepts/feature-lifecycle-management#self-service-features) feature. See [Manage Early Access and Beta features](https://help.okta.com/okta_help.htm?id&#x3D;ext_secur_manage_ea_bata) to enable the feature. | [optional] 
**created** | **datetime** |  | [optional] [readonly] 
**credentials** | [**AuthorizationServerCredentials**](AuthorizationServerCredentials.md) |  | [optional] 
**default_audience** | **str** | &lt;x-lifecycle-container&gt;&lt;x-lifecycle class&#x3D;\&quot;ea\&quot;&gt;&lt;/x-lifecycle&gt;&lt;/x-lifecycle-container&gt;The default audience URL that&#39;s used as the &#x60;aud&#x60; claim in access tokens when the request doesn&#39;t specify a &#x60;resource&#x60; parameter and there is no resource from an earlier authorization request. It must be one of the values in the &#x60;audiences&#x60; array.  &gt; **Note:** Multiple audiences for custom authorization servers is a [self-service Early Access (EA)](https://developer.okta.com/docs/concepts/feature-lifecycle-management#self-service-features) feature. See [Manage Early Access and Beta features](https://help.okta.com/okta_help.htm?id&#x3D;ext_secur_manage_ea_bata) to enable the feature. | [optional] 
**description** | **str** | The description of the custom authorization server | [optional] 
**id** | **str** | The ID of the custom authorization server | [optional] [readonly] 
**issuer** | **str** | The complete URL for the custom authorization server. This becomes the &#x60;iss&#x60; claim in an access token. | [optional] 
**issuer_mode** | **str** | Indicates which value is specified in the issuer of the tokens that a custom authorization server returns: the Okta org domain URL or a custom domain URL.  &#x60;issuerMode&#x60; is visible if you have a custom URL domain configured or the Dynamic Issuer Mode feature enabled. If you have a custom URL domain configured, you can set a custom domain URL in a custom authorization server, and this property is returned in the appropriate responses.  When set to &#x60;ORG_URL&#x60;, then in responses, &#x60;issuer&#x60; is the Okta org domain URL: &#x60;https://${yourOktaDomain}&#x60;.  When set to &#x60;CUSTOM_URL&#x60;, then in responses, &#x60;issuer&#x60; is the custom domain URL configured in the administration user interface.  When set to &#x60;DYNAMIC&#x60;, then in responses, &#x60;issuer&#x60; is the custom domain URL if the OAuth 2.0 request was sent to the custom domain, or is the Okta org&#39;s domain URL if the OAuth 2.0 request was sent to the original Okta org domain.  After you configure a custom URL domain, all new custom authorization servers use &#x60;CUSTOM_URL&#x60; by default. If the Dynamic Issuer Mode feature is enabled, then all new custom authorization servers use &#x60;DYNAMIC&#x60; by default. All existing custom authorization servers continue to use the original value until they&#39;re changed using the Admin Console or the API. This way, existing integrations with the client and resource server continue to work after the feature is enabled. | [optional] 
**jwks** | [**ResourceServerJsonWebKeys**](ResourceServerJsonWebKeys.md) |  | [optional] 
**jwks_uri** | **str** | URL string that references a JSON Web Key Set for encrypting JWTs minted by the custom authorization server | [optional] 
**last_updated** | **datetime** |  | [optional] [readonly] 
**name** | **str** | The name of the custom authorization server | [optional] 
**status** | [**LifecycleStatus**](LifecycleStatus.md) |  | [optional] 
**links** | [**AuthServerLinks**](AuthServerLinks.md) |  | [optional] 

## Example

```python
from okta.models.authorization_server import AuthorizationServer

# TODO update the JSON string below
json = "{}"
# create an instance of AuthorizationServer from a JSON string
authorization_server_instance = AuthorizationServer.from_json(json)
# print the JSON string representation of the object
print(AuthorizationServer.to_json())

# convert the object into a dict
authorization_server_dict = authorization_server_instance.to_dict()
# create an instance of AuthorizationServer from a dict
authorization_server_from_dict = AuthorizationServer.from_dict(authorization_server_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


