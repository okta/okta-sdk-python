# HrefObjectWebLink


## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**hints** | [**HrefHints**](HrefHints.md) |  | [optional] 
**href** | **str** | Link URI | 
**name** | **str** | Link name | [optional] [readonly] 
**templated** | **bool** | Indicates whether the link object&#39;s &#x60;href&#x60; property is a URI template. | [optional] [readonly] 
**type** | **str** | The media type of the link. If omitted, it is implicitly &#x60;application/json&#x60;. | [optional] [readonly] 

## Example

```python
from okta.models.href_object_web_link import HrefObjectWebLink

# TODO update the JSON string below
json = "{}"
# create an instance of HrefObjectWebLink from a JSON string
href_object_web_link_instance = HrefObjectWebLink.from_json(json)
# print the JSON string representation of the object
print(HrefObjectWebLink.to_json())

# convert the object into a dict
href_object_web_link_dict = href_object_web_link_instance.to_dict()
# create an instance of HrefObjectWebLink from a dict
href_object_web_link_from_dict = HrefObjectWebLink.from_dict(href_object_web_link_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


