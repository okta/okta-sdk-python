# ExpressConfiguration

Auth0 tenant details used to enable Express Configuration on an OIN Integration submission. Populates the submission's sign-on, authentication, and app settings so that admins can configure the app through the Express Configuration flow.

## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**application_client_id** | **str** | The client ID of the SaaS application that end users sign in to | 
**initiate_login_uri_template** | **str** | The URL template that Okta uses to launch the app from the end-user dashboard. Supports template variables &#x60;{organization_name}&#x60;, &#x60;{organization_id}&#x60;, and &#x60;{connection_name}&#x60;. | [optional] 
**login_domain** | **str** | The Auth0 admin login domain that Okta redirects to as part of the consent flow in a web browser. Use the custom domain name if one is configured in Auth0. | 
**oin_client_id** | **str** | The client ID of the additional client application that Auth0 creates for the OIN administrator consent flow between Okta and Auth0 | 
**tenant_domain** | **str** | The Auth0 tenant domain (for example, &#x60;example.auth0.com&#x60;) | 

## Example

```python
from okta.models.express_configuration import ExpressConfiguration

# TODO update the JSON string below
json = "{}"
# create an instance of ExpressConfiguration from a JSON string
express_configuration_instance = ExpressConfiguration.from_json(json)
# print the JSON string representation of the object
print(ExpressConfiguration.to_json())

# convert the object into a dict
express_configuration_dict = express_configuration_instance.to_dict()
# create an instance of ExpressConfiguration from a dict
express_configuration_from_dict = ExpressConfiguration.from_dict(express_configuration_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


