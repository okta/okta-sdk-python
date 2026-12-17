# XaaRequestingApp

Client app configuration for XAA.  If `byokEnforced` is `false`, you must provide at least one of `resourceRegistrations` or `cimdUrl`.

## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**byok_enforced** | **bool** | Indicates whether Bring Your Own Key (BYOK) is enforced for the client app. | [optional] 
**cimd_url** | **str** | URL of the client app&#39;s Client ID Metadata Document (CIMD). | [optional] 
**resource_registrations** | [**List[XaaResourceRegistration]**](XaaResourceRegistration.md) | Specifies the list of resource issuer and client ID registrations that this client app is authorized to use for ID-JAG requests. | [optional] 

## Example

```python
from okta.models.xaa_requesting_app import XaaRequestingApp

# TODO update the JSON string below
json = "{}"
# create an instance of XaaRequestingApp from a JSON string
xaa_requesting_app_instance = XaaRequestingApp.from_json(json)
# print the JSON string representation of the object
print(XaaRequestingApp.to_json())

# convert the object into a dict
xaa_requesting_app_dict = xaa_requesting_app_instance.to_dict()
# create an instance of XaaRequestingApp from a dict
xaa_requesting_app_from_dict = XaaRequestingApp.from_dict(xaa_requesting_app_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


