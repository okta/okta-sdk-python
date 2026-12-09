# BrandWithEmbeddedAllOfLinks


## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**var_self** | [**HrefObjectSelfLink**](HrefObjectSelfLink.md) |  | [optional] 
**themes** | [**HrefObject**](HrefObject.md) |  | [optional] 

## Example

```python
from okta.models.brand_with_embedded_all_of_links import BrandWithEmbeddedAllOfLinks

# TODO update the JSON string below
json = "{}"
# create an instance of BrandWithEmbeddedAllOfLinks from a JSON string
brand_with_embedded_all_of_links_instance = BrandWithEmbeddedAllOfLinks.from_json(json)
# print the JSON string representation of the object
print(BrandWithEmbeddedAllOfLinks.to_json())

# convert the object into a dict
brand_with_embedded_all_of_links_dict = brand_with_embedded_all_of_links_instance.to_dict()
# create an instance of BrandWithEmbeddedAllOfLinks from a dict
brand_with_embedded_all_of_links_from_dict = BrandWithEmbeddedAllOfLinks.from_dict(brand_with_embedded_all_of_links_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


