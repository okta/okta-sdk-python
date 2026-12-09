# OAuth2ClientJsonWebKeyECResponse

An EC signing key

## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**kid** | **str** | Unique identifier of the JSON Web Key in the OAUth 2.0 client&#39;s JWKS | [optional] 
**status** | **str** | Status of the OAuth 2.0 client JSON Web Key | [optional] [default to 'ACTIVE']
**created** | **str** | Timestamp when the OAuth 2.0 client JSON Web Key was created | [optional] [readonly] 
**id** | **str** | The unique ID of the OAuth client JSON Web Key | [optional] [readonly] 
**last_updated** | **str** | Timestamp when the OAuth 2.0 client JSON Web Key was updated | [optional] [readonly] 
**links** | [**OAuthClientSecretLinks**](OAuthClientSecretLinks.md) |  | [optional] 
**kty** | **str** | Cryptographic algorithm family for the certificate&#39;s key pair | [optional] 
**x** | **str** | The public x coordinate for the elliptic curve point | [optional] 
**y** | **str** | The public y coordinate for the elliptic curve point | [optional] 
**alg** | **str** | Algorithm used in the key | [optional] 
**use** | **str** | Acceptable use of the JSON Web Key | [optional] 

## Example

```python
from okta.models.o_auth2_client_json_web_key_ec_response import OAuth2ClientJsonWebKeyECResponse

# TODO update the JSON string below
json = "{}"
# create an instance of OAuth2ClientJsonWebKeyECResponse from a JSON string
o_auth2_client_json_web_key_ec_response_instance = OAuth2ClientJsonWebKeyECResponse.from_json(json)
# print the JSON string representation of the object
print(OAuth2ClientJsonWebKeyECResponse.to_json())

# convert the object into a dict
o_auth2_client_json_web_key_ec_response_dict = o_auth2_client_json_web_key_ec_response_instance.to_dict()
# create an instance of OAuth2ClientJsonWebKeyECResponse from a dict
o_auth2_client_json_web_key_ec_response_from_dict = OAuth2ClientJsonWebKeyECResponse.from_dict(o_auth2_client_json_web_key_ec_response_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


