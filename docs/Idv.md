# Idv

Identity Verification (IDV) protocol configuration for identity verification.

## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**authorize_url** | **str** | URL of the authorization endpoint | 
**config_url** | **str** | URL of the configuration endpoint | 
**issuer_url** | **str** | URL of the token issuer | 
**jwks_url** | **str** | URL of the JSON Web Key Set (JWKS) endpoint | 
**par_url** | **str** | URL of the Pushed Authorization Request (PAR) endpoint | 
**privacy_policy_url** | **str** | URL of the privacy policy | 
**terms_of_use_url** | **str** | URL of the terms of use | 
**token_url** | **str** | URL of the token endpoint | 

## Example

```python
from okta.models.idv import Idv

# TODO update the JSON string below
json = "{}"
# create an instance of Idv from a JSON string
idv_instance = Idv.from_json(json)
# print the JSON string representation of the object
print(Idv.to_json())

# convert the object into a dict
idv_dict = idv_instance.to_dict()
# create an instance of Idv from a dict
idv_from_dict = Idv.from_dict(idv_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


