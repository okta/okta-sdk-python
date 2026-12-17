# SamlAcsUrlsInner


## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**index** | **float** | Index of ACS URL. You can&#39;t reuse the same index in the ACS URL array. | [optional] 
**url** | **str** | Assertion Consumer Service (ACS) URL | 

## Example

```python
from okta.models.saml_acs_urls_inner import SamlAcsUrlsInner

# TODO update the JSON string below
json = "{}"
# create an instance of SamlAcsUrlsInner from a JSON string
saml_acs_urls_inner_instance = SamlAcsUrlsInner.from_json(json)
# print the JSON string representation of the object
print(SamlAcsUrlsInner.to_json())

# convert the object into a dict
saml_acs_urls_inner_dict = saml_acs_urls_inner_instance.to_dict()
# create an instance of SamlAcsUrlsInner from a dict
saml_acs_urls_inner_from_dict = SamlAcsUrlsInner.from_dict(saml_acs_urls_inner_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


