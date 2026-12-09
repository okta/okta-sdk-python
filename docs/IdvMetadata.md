# IdvMetadata

Metadata about the IDV vendor. Available for `IDV_STANDARD` IdPs and IDV vendors that are published through the Okta Integration Network (OIN).

## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**config_url** | **str** | A URL that links to the IDV vendor&#39;s own setup or configuration guide | [optional] 
**privacy_policy** | **str** | A URL that links to the privacy policy for the IDV vendor | [optional] 
**terms_of_use** | **str** | A URL that links to the terms of use for the IDV vendor | [optional] 
**vendor_display_name** | **str** | The display name of the IDV vendor | [optional] 

## Example

```python
from okta.models.idv_metadata import IdvMetadata

# TODO update the JSON string below
json = "{}"
# create an instance of IdvMetadata from a JSON string
idv_metadata_instance = IdvMetadata.from_json(json)
# print the JSON string representation of the object
print(IdvMetadata.to_json())

# convert the object into a dict
idv_metadata_dict = idv_metadata_instance.to_dict()
# create an instance of IdvMetadata from a dict
idv_metadata_from_dict = IdvMetadata.from_dict(idv_metadata_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


