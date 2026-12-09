# OAUTH2JWTBEARERGRANT


## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**audience** | **str** | The URI of the authorization server that verifies the token. This is typically the token URI of your JWT. | [optional] 
**client_id** | **str** | The client ID that&#39;s used to access your SMTP server. This client ID is obtained when you create an OAuth 2.0 app with your email provider. | [optional] 
**issuer** | **str** | The unique ID of the entity that creates the JWT. This can sometimes be the email address of the user who creates the JWT. Check with your email provider for the correct value. | [optional] 
**key_id** | **str** | The ID of the private key that&#39;s used to sign the JWT | [optional] 
**private_key** | **str** | The secret RSA key that&#39;s used to cryptographically sign the JWT | [optional] 
**scopes** | **List[str]** | List of OAuth 2.0 scopes for your SMTP server. You must provide a scope that allows your email server to send emails. | [optional] 
**signing_algorithm** | **str** | The signing algorithm that&#39;s used to sign the JWT | [optional] 
**subject** | **str** | The email address of the user account that the OAuth 2.0 app impersonates to send emails | [optional] 
**token_endpoint** | **str** | The email provider&#39;s specific URL where the OAuth 2.0 app sends its credentials (or signed JWT) to exchange them for an access token | [optional] 

## Example

```python
from okta.models.oauth2_jwtbearergrant import OAUTH2JWTBEARERGRANT

# TODO update the JSON string below
json = "{}"
# create an instance of OAUTH2JWTBEARERGRANT from a JSON string
oauth2_jwtbearergrant_instance = OAUTH2JWTBEARERGRANT.from_json(json)
# print the JSON string representation of the object
print(OAUTH2JWTBEARERGRANT.to_json())

# convert the object into a dict
oauth2_jwtbearergrant_dict = oauth2_jwtbearergrant_instance.to_dict()
# create an instance of OAUTH2JWTBEARERGRANT from a dict
oauth2_jwtbearergrant_from_dict = OAUTH2JWTBEARERGRANT.from_dict(oauth2_jwtbearergrant_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


