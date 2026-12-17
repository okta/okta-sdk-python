# SignInPageRoot

The sign-in page sub-resources. Extends `PageRoot` with the sign-in-page-only `widgetConfigurationSchema` expand value (requires the SIW_CONFIG_JSON_CUSTOMIZATION feature).

## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**embedded** | [**SignInPageRootAllOfEmbedded**](SignInPageRootAllOfEmbedded.md) |  | [optional] 
**links** | [**PageRootLinks**](PageRootLinks.md) |  | [optional] 

## Example

```python
from okta.models.sign_in_page_root import SignInPageRoot

# TODO update the JSON string below
json = "{}"
# create an instance of SignInPageRoot from a JSON string
sign_in_page_root_instance = SignInPageRoot.from_json(json)
# print the JSON string representation of the object
print(SignInPageRoot.to_json())

# convert the object into a dict
sign_in_page_root_dict = sign_in_page_root_instance.to_dict()
# create an instance of SignInPageRoot from a dict
sign_in_page_root_from_dict = SignInPageRoot.from_dict(sign_in_page_root_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


