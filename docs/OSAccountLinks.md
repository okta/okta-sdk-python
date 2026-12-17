# OSAccountLinks


## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**device** | [**HrefObject**](HrefObject.md) |  | [optional] 
**var_self** | [**HrefObject**](HrefObject.md) |  | [optional] 

## Example

```python
from okta.models.os_account_links import OSAccountLinks

# TODO update the JSON string below
json = "{}"
# create an instance of OSAccountLinks from a JSON string
os_account_links_instance = OSAccountLinks.from_json(json)
# print the JSON string representation of the object
print(OSAccountLinks.to_json())

# convert the object into a dict
os_account_links_dict = os_account_links_instance.to_dict()
# create an instance of OSAccountLinks from a dict
os_account_links_from_dict = OSAccountLinks.from_dict(os_account_links_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


