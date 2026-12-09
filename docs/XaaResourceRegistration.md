# XaaResourceRegistration

Specifies a resource issuer and client ID registration pair for a XAA client application.

## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**client_id** | **str** | The OAuth 2.0 client ID registered with the resource server | 
**resource_issuer_url** | **str** | The OAuth 2.0 issuer URL of the resource server this client is registered against | 

## Example

```python
from okta.models.xaa_resource_registration import XaaResourceRegistration

# TODO update the JSON string below
json = "{}"
# create an instance of XaaResourceRegistration from a JSON string
xaa_resource_registration_instance = XaaResourceRegistration.from_json(json)
# print the JSON string representation of the object
print(XaaResourceRegistration.to_json())

# convert the object into a dict
xaa_resource_registration_dict = xaa_resource_registration_instance.to_dict()
# create an instance of XaaResourceRegistration from a dict
xaa_resource_registration_from_dict = XaaResourceRegistration.from_dict(xaa_resource_registration_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


