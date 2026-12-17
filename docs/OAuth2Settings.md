# OAuth2Settings

OAuth 2.0 configuration used for authType `OAUTH2`

## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**authorize_endpoint** | **str** | The URL to the authorization server&#39;s authorize endpoint. Not required when &#x60;grantType&#x60; is &#x60;CLIENT_CREDENTIALS&#x60;, which has no authorize step. | [optional] 
**client_id** | **str** | The OAuth 2.0 client identifier. This property isn&#39;t required if &#x60;grantType&#x60; is &#x60;CLIENT_CREDENTIALS&#x60; because client ID is provided from the app instance instead of the app integration. | [optional] 
**client_secret** | **str** | The OAuth 2.0 client secret. This property isn&#39;t required if &#x60;grantType&#x60; is  &#x60;CLIENT_CREDENTIALS&#x60; because client secret is provided from the app instance instead  of the app integration. | [optional] 
**grant_type** | [**OAuth2GrantType**](OAuth2GrantType.md) |  | [optional] 
**public_key** | [**OAuth2SettingsPublicKey**](OAuth2SettingsPublicKey.md) |  | [optional] 
**scopes** | **List[str]** | List of OAuth 2.0 scopes | [optional] 
**token_endpoint** | **str** | The URL to the authorization server&#39;s token endpoint | 

## Example

```python
from okta.models.o_auth2_settings import OAuth2Settings

# TODO update the JSON string below
json = "{}"
# create an instance of OAuth2Settings from a JSON string
o_auth2_settings_instance = OAuth2Settings.from_json(json)
# print the JSON string representation of the object
print(OAuth2Settings.to_json())

# convert the object into a dict
o_auth2_settings_dict = o_auth2_settings_instance.to_dict()
# create an instance of OAuth2Settings from a dict
o_auth2_settings_from_dict = OAuth2Settings.from_dict(o_auth2_settings_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


