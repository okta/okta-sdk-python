# OAUTH2CLIENTCREDENTIALSCREATE


## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**client_id** | **str** | The client ID that&#39;s used to access your SMTP server. This client ID is obtained when you create an OAuth 2.0 app with your email provider. | 
**client_secret** | **str** | The client secret that&#39;s used to access your SMTP server. This client secret is obtained when you create an OAuth 2.0 app with your email provider. | 
**scopes** | **List[str]** | List of OAuth 2.0 scopes for your SMTP server. You must provide a scope that allows your email server to send emails. | 
**token_endpoint** | **str** | The email provider&#39;s specific URL where the OAuth 2.0 app sends its credentials (or signed JWT) to exchange them for an access token | 
**token_endpoint_auth_method** | **str** | This method determines how your OAuth 2.0 app sends its credentials (&#x60;client_id&#x60; and &#x60;client_secret&#x60;) to the provider&#39;s server when requesting an access token. | 

## Example

```python
from okta.models.oauth2_clientcredentialscreate import OAUTH2CLIENTCREDENTIALSCREATE

# TODO update the JSON string below
json = "{}"
# create an instance of OAUTH2CLIENTCREDENTIALSCREATE from a JSON string
oauth2_clientcredentialscreate_instance = OAUTH2CLIENTCREDENTIALSCREATE.from_json(json)
# print the JSON string representation of the object
print(OAUTH2CLIENTCREDENTIALSCREATE.to_json())

# convert the object into a dict
oauth2_clientcredentialscreate_dict = oauth2_clientcredentialscreate_instance.to_dict()
# create an instance of OAUTH2CLIENTCREDENTIALSCREATE from a dict
oauth2_clientcredentialscreate_from_dict = OAUTH2CLIENTCREDENTIALSCREATE.from_dict(oauth2_clientcredentialscreate_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


