# UnconfirmedUserResponseSchemaUsersInner


## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**external_id** | **str** | The ID of the user in the target app that&#39;s linked to the Okta application user object. This value is the native app-specific identifier or primary key for the user in the target app.  The &#x60;externalId&#x60; is set during import when the user is confirmed (reconciled) or during provisioning when the user is created in the target app. This value isn&#39;t populated for SSO app assignments (for example, SAML or SWA) because it isn&#39;t synchronized with a target app. | [optional] [readonly] 
**credentials** | [**AppUserCredentials**](AppUserCredentials.md) |  | [optional] 
**profile** | **Dict[str, object]** | Specifies the default and custom profile properties for a user. Properties that are visible in the Admin Console for an app assignment can also be assigned through the API. Some properties are reference properties that are imported from the target app and can&#39;t be configured. See [profile](/openapi/okta-management/management/tags/user/other/getuser#user/getuser/t&#x3D;response&amp;c&#x3D;200&amp;path&#x3D;profile).  | [optional] 

## Example

```python
from okta.models.unconfirmed_user_response_schema_users_inner import UnconfirmedUserResponseSchemaUsersInner

# TODO update the JSON string below
json = "{}"
# create an instance of UnconfirmedUserResponseSchemaUsersInner from a JSON string
unconfirmed_user_response_schema_users_inner_instance = UnconfirmedUserResponseSchemaUsersInner.from_json(json)
# print the JSON string representation of the object
print(UnconfirmedUserResponseSchemaUsersInner.to_json())

# convert the object into a dict
unconfirmed_user_response_schema_users_inner_dict = unconfirmed_user_response_schema_users_inner_instance.to_dict()
# create an instance of UnconfirmedUserResponseSchemaUsersInner from a dict
unconfirmed_user_response_schema_users_inner_from_dict = UnconfirmedUserResponseSchemaUsersInner.from_dict(unconfirmed_user_response_schema_users_inner_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


