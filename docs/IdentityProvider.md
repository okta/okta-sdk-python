# IdentityProvider


## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**capabilities** | [**List[IdentityProviderCapability]**](IdentityProviderCapability.md) | &lt;x-lifecycle-container&gt;&lt;x-lifecycle class&#x3D;\&quot;oie\&quot;&gt;&lt;/x-lifecycle&gt;&lt;/x-lifecycle-container&gt;The capabilities of an OIDC IdP. This array is only supported for &#x60;OIDC&#x60; IdPs. * Set &#x60;capabilities&#x60; to &#x60;[\&quot;XAA\&quot;]&#x60; for an IdP that only issues Identity Assertion JWT Authorization Grants (ID-JAGs) for Cross App Access (XAA). With &#x60;[\&quot;XAA\&quot;]&#x60;, &#x60;protocol.endpoints.authorization&#x60;, &#x60;protocol.endpoints.token&#x60;, and &#x60;protocol.credentials.client.client_secret&#x60; aren&#39;t required. &#x60;protocol.issuer&#x60; and &#x60;protocol.endpoints.jwks&#x60; are still required. * Set &#x60;capabilities&#x60; to &#x60;[\&quot;SSO\&quot;, \&quot;XAA\&quot;]&#x60; for an IdP that signs users in to Okta and also issues ID-JAGs for XAA. All the standard OIDC IdP properties are required.  Setting &#x60;capabilities&#x60; doesn&#39;t enable XAA for the IdP. To accept ID-JAGs from the IdP, set its IdP usage to **Cross App Access only** or **SSO and Cross App Access** in the Admin Console.  You can&#39;t set &#x60;capabilities&#x60; to &#x60;[\&quot;XAA\&quot;]&#x60; on an IdP whose IdP usage includes SSO or factor authentication. | [optional] 
**created** | **datetime** | Timestamp when the object was created | [optional] [readonly] 
**id** | **str** | Unique key for the IdP | [optional] [readonly] 
**issuer_mode** | [**IdentityProviderIssuerMode**](IdentityProviderIssuerMode.md) |  | [optional] [default to IdentityProviderIssuerMode.DYNAMIC]
**last_updated** | **datetime** | Timestamp when the object was last updated | [optional] [readonly] 
**name** | **str** | Unique name for the IdP | [optional] 
**policy** | [**IdentityProviderPolicy**](IdentityProviderPolicy.md) |  | [optional] 
**properties** | [**IdentityProviderProperties**](IdentityProviderProperties.md) |  | [optional] 
**protocol** | [**IdentityProviderProtocol**](IdentityProviderProtocol.md) |  | [optional] 
**status** | [**LifecycleStatus**](LifecycleStatus.md) |  | [optional] 
**type** | [**IdentityProviderType**](IdentityProviderType.md) |  | [optional] 
**links** | [**IdentityProviderLinks**](IdentityProviderLinks.md) |  | [optional] 

## Example

```python
from okta.models.identity_provider import IdentityProvider

# TODO update the JSON string below
json = "{}"
# create an instance of IdentityProvider from a JSON string
identity_provider_instance = IdentityProvider.from_json(json)
# print the JSON string representation of the object
print(IdentityProvider.to_json())

# convert the object into a dict
identity_provider_dict = identity_provider_instance.to_dict()
# create an instance of IdentityProvider from a dict
identity_provider_from_dict = IdentityProvider.from_dict(identity_provider_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


