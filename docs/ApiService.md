# ApiService

API service integration settings

## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**authentication_method** | **str** | Specifies the authentication method used by the API service app for requesting an access token | 
**scopes** | **List[str]** | A list of Okta OAuth 2.0 scopes required for the API service app to function | 
**setup_instructions_uri** | **str** | The URL for the API service integration configuration document | [optional] 

## Example

```python
from okta.models.api_service import ApiService

# TODO update the JSON string below
json = "{}"
# create an instance of ApiService from a JSON string
api_service_instance = ApiService.from_json(json)
# print the JSON string representation of the object
print(ApiService.to_json())

# convert the object into a dict
api_service_dict = api_service_instance.to_dict()
# create an instance of ApiService from a dict
api_service_from_dict = ApiService.from_dict(api_service_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


