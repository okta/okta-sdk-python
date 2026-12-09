# GlobalTokenRevocation


## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**auth_method** | **str** | Authentication method &lt;br&gt; **Note:** Currently, only the &#x60;SIGNED_JWT&#x60; method is supported | [optional] 
**endpoint** | **str** | URL of the authorization server&#39;s global token revocation endpoint | 
**partial_support** | **bool** | Allow partial support for Universal Logout | [default to False]
**subject_format** | **str** | The format of the subject | 

## Example

```python
from okta.models.global_token_revocation import GlobalTokenRevocation

# TODO update the JSON string below
json = "{}"
# create an instance of GlobalTokenRevocation from a JSON string
global_token_revocation_instance = GlobalTokenRevocation.from_json(json)
# print the JSON string representation of the object
print(GlobalTokenRevocation.to_json())

# convert the object into a dict
global_token_revocation_dict = global_token_revocation_instance.to_dict()
# create an instance of GlobalTokenRevocation from a dict
global_token_revocation_from_dict = GlobalTokenRevocation.from_dict(global_token_revocation_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


