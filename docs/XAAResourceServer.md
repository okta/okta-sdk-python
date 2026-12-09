# XAAResourceServer

XAA resource server metadata for an app instance

## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**aud_tenant_required** | **bool** | Indicates whether the ID-JAG audience for this resource server must carry a tenant claim. When &#x60;true&#x60;, a tenant value is collected from the customer when the app is configured and is included in the ID-JAG JWT audience. When absent, this property defaults to &#x60;false&#x60;, which is the case for single-tenant resource servers.  | [optional] [readonly] 
**cimd_supported** | **bool** | Indicates whether this resource server supports Client ID Metadata Documents (CIMD)  | [optional] [readonly] 
**issuer** | **str** | The issuer URL that identifies the authorization server for the app (resource server).  The &#x60;issuer&#x60; property from the OIN catalog integration can be an expression that supports the [Okta Expression Language&#39;s app properties](https://developer.okta.com/docs/reference/okta-expression-language/#application-properties), and contains the app properties that represent the customer tenant. For example, when the &#x60;issuer&#x60; on the OIN catalog integration is &#x60;https://{app.subdomain}.example.com/&#x60;, the app instance&#39;s &#x60;issuer&#x60; property is resolved to &#x60;https://mydomain.example.com&#x60; if the &#x60;subdomain&#x60; app property variable is set to &#x60;mydomain&#x60;. The fully resolved value is returned.  | [optional] [readonly] 
**protected_resources** | **List[str]** | The resource URLs protected by this resource server | [optional] [readonly] 
**scopes** | **List[str]** | The OAuth 2.0 scopes that this resource server accepts | [optional] [readonly] 

## Example

```python
from okta.models.xaa_resource_server import XAAResourceServer

# TODO update the JSON string below
json = "{}"
# create an instance of XAAResourceServer from a JSON string
xaa_resource_server_instance = XAAResourceServer.from_json(json)
# print the JSON string representation of the object
print(XAAResourceServer.to_json())

# convert the object into a dict
xaa_resource_server_dict = xaa_resource_server_instance.to_dict()
# create an instance of XAAResourceServer from a dict
xaa_resource_server_from_dict = XAAResourceServer.from_dict(xaa_resource_server_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


