# OidcIssuer

OIDC issuer identifier (issuer URL / expected `iss` value) for the external IdP

## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**url** | **str** | Issuer URL identifying the external IdP (the expected &#x60;iss&#x60; value in OIDC tokens) | [optional] 

## Example

```python
from okta.models.oidc_issuer import OidcIssuer

# TODO update the JSON string below
json = "{}"
# create an instance of OidcIssuer from a JSON string
oidc_issuer_instance = OidcIssuer.from_json(json)
# print the JSON string representation of the object
print(OidcIssuer.to_json())

# convert the object into a dict
oidc_issuer_dict = oidc_issuer_instance.to_dict()
# create an instance of OidcIssuer from a dict
oidc_issuer_from_dict = OidcIssuer.from_dict(oidc_issuer_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


