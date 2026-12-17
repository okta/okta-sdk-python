# XaaResourceApp

Resource server (Resource Application Server - RAS) configuration for XAA

## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**aud_tenant_required** | **bool** | Indicates whether the ID-JAG audience for this resource server must carry a tenant claim identifying the customer org. Only applies to multi-tenant resource servers | [optional] [default to False]
**cimd_supported** | **bool** | Indicates whether the resource server supports Client ID Metadata Documents (CIMD) for requesting-app client discovery | [optional] [default to False]
**issuer** | **str** | The OAuth 2.0 issuer URL of the resource server | 
**protected_resources** | **List[str]** | List of protected resource URLs | [optional] 
**scopes** | **List[str]** | Specifies the list of OAuth 2.0 scopes supported by the resource server | [optional] 

## Example

```python
from okta.models.xaa_resource_app import XaaResourceApp

# TODO update the JSON string below
json = "{}"
# create an instance of XaaResourceApp from a JSON string
xaa_resource_app_instance = XaaResourceApp.from_json(json)
# print the JSON string representation of the object
print(XaaResourceApp.to_json())

# convert the object into a dict
xaa_resource_app_dict = xaa_resource_app_instance.to_dict()
# create an instance of XaaResourceApp from a dict
xaa_resource_app_from_dict = XaaResourceApp.from_dict(xaa_resource_app_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


