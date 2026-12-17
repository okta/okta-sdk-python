# SsoCapability

SSO capability configuration with embedded protocol details

## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**capability** | **str** | SSO capability identifier | 
**supported_protocols** | **List[str]** | List of supported SSO protocols | 

## Example

```python
from okta.models.sso_capability import SsoCapability

# TODO update the JSON string below
json = "{}"
# create an instance of SsoCapability from a JSON string
sso_capability_instance = SsoCapability.from_json(json)
# print the JSON string representation of the object
print(SsoCapability.to_json())

# convert the object into a dict
sso_capability_dict = sso_capability_instance.to_dict()
# create an instance of SsoCapability from a dict
sso_capability_from_dict = SsoCapability.from_dict(sso_capability_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


