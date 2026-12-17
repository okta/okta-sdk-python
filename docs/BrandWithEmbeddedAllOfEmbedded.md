# BrandWithEmbeddedAllOfEmbedded


## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**themes** | [**List[ThemeResponse]**](ThemeResponse.md) |  | [optional] 
**domains** | [**List[DomainResponse]**](DomainResponse.md) |  | [optional] 
**email_domain** | [**EmailDomainResponse**](EmailDomainResponse.md) |  | [optional] 

## Example

```python
from okta.models.brand_with_embedded_all_of_embedded import BrandWithEmbeddedAllOfEmbedded

# TODO update the JSON string below
json = "{}"
# create an instance of BrandWithEmbeddedAllOfEmbedded from a JSON string
brand_with_embedded_all_of_embedded_instance = BrandWithEmbeddedAllOfEmbedded.from_json(json)
# print the JSON string representation of the object
print(BrandWithEmbeddedAllOfEmbedded.to_json())

# convert the object into a dict
brand_with_embedded_all_of_embedded_dict = brand_with_embedded_all_of_embedded_instance.to_dict()
# create an instance of BrandWithEmbeddedAllOfEmbedded from a dict
brand_with_embedded_all_of_embedded_from_dict = BrandWithEmbeddedAllOfEmbedded.from_dict(brand_with_embedded_all_of_embedded_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


