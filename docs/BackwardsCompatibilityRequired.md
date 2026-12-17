# BackwardsCompatibilityRequired

Indicates whether backwards compatibility testing is required per protocol

## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**oidc** | **bool** | Indicates that backwards compatibility testing is required for OIDC | [readonly] 
**saml** | **bool** | Indicates that backwards compatibility testing is required for SAML 2.0 | [readonly] 
**scim** | **bool** | Indicates that backwards compatibility testing is required for SCIM 2.0 | [readonly] 

## Example

```python
from okta.models.backwards_compatibility_required import BackwardsCompatibilityRequired

# TODO update the JSON string below
json = "{}"
# create an instance of BackwardsCompatibilityRequired from a JSON string
backwards_compatibility_required_instance = BackwardsCompatibilityRequired.from_json(json)
# print the JSON string representation of the object
print(BackwardsCompatibilityRequired.to_json())

# convert the object into a dict
backwards_compatibility_required_dict = backwards_compatibility_required_instance.to_dict()
# create an instance of BackwardsCompatibilityRequired from a dict
backwards_compatibility_required_from_dict = BackwardsCompatibilityRequired.from_dict(backwards_compatibility_required_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


