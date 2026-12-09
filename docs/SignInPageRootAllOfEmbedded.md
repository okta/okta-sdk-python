# SignInPageRootAllOfEmbedded


## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**widget_configuration_schema** | **str** | &lt;x-lifecycle-container&gt;&lt;x-lifecycle class&#x3D;\&quot;oie\&quot;&gt;&lt;/x-lifecycle&gt;&lt;/x-lifecycle-container&gt;The schema used to validate &#x60;widgetConfiguration&#x60;. Returned as a JSON-serialized string (a JSON Schema document encoded as a string), not a JSON object, so clients must parse it to obtain the schema. | [optional] 

## Example

```python
from okta.models.sign_in_page_root_all_of_embedded import SignInPageRootAllOfEmbedded

# TODO update the JSON string below
json = "{}"
# create an instance of SignInPageRootAllOfEmbedded from a JSON string
sign_in_page_root_all_of_embedded_instance = SignInPageRootAllOfEmbedded.from_json(json)
# print the JSON string representation of the object
print(SignInPageRootAllOfEmbedded.to_json())

# convert the object into a dict
sign_in_page_root_all_of_embedded_dict = sign_in_page_root_all_of_embedded_instance.to_dict()
# create an instance of SignInPageRootAllOfEmbedded from a dict
sign_in_page_root_all_of_embedded_from_dict = SignInPageRootAllOfEmbedded.from_dict(sign_in_page_root_all_of_embedded_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


