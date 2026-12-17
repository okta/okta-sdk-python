# UpdateDomain


## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**brand_id** | **str** | The &#x60;id&#x60; of the brand used to replace the existing brand. | 
**classic_brand_id** | **str** | &lt;x-lifecycle-container&gt;&lt;x-lifecycle class&#x3D;\&quot;ea\&quot;&gt;&lt;/x-lifecycle&gt;&lt;/x-lifecycle-container&gt;The ID of the classic brand to associate with this domain. Must reference a classic brand and not a normal brand. Only applicable for orgs with the &#x60;OIE_CLASSIC_INTEROP&#x60; feature enabled.  &gt; **Note:** &#x60;classicBrandId&#x60; can only be updated on classic domains — domains that existed prior to the OIE upgrade and already have a classic brand association. It can&#39;t be set on newly created custom domains and can&#39;t be removed once set. | [optional] 

## Example

```python
from okta.models.update_domain import UpdateDomain

# TODO update the JSON string below
json = "{}"
# create an instance of UpdateDomain from a JSON string
update_domain_instance = UpdateDomain.from_json(json)
# print the JSON string representation of the object
print(UpdateDomain.to_json())

# convert the object into a dict
update_domain_dict = update_domain_instance.to_dict()
# create an instance of UpdateDomain from a dict
update_domain_from_dict = UpdateDomain.from_dict(update_domain_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


