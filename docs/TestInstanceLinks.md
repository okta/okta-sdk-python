# TestInstanceLinks

Links related to the app instance.

## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**app_links** | [**List[HrefObject]**](HrefObject.md) |  | [optional] 
**logo** | [**List[HrefObject]**](HrefObject.md) |  | [optional] 

## Example

```python
from okta.models.test_instance_links import TestInstanceLinks

# TODO update the JSON string below
json = "{}"
# create an instance of TestInstanceLinks from a JSON string
test_instance_links_instance = TestInstanceLinks.from_json(json)
# print the JSON string representation of the object
print(TestInstanceLinks.to_json())

# convert the object into a dict
test_instance_links_dict = test_instance_links_instance.to_dict()
# create an instance of TestInstanceLinks from a dict
test_instance_links_from_dict = TestInstanceLinks.from_dict(test_instance_links_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


