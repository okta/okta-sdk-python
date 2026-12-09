# BASICSMTPAUTHCREATE


## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**password** | **str** | The password of the user account that&#39;s used to sign in to your SMTP server | 

## Example

```python
from okta.models.basicsmtpauthcreate import BASICSMTPAUTHCREATE

# TODO update the JSON string below
json = "{}"
# create an instance of BASICSMTPAUTHCREATE from a JSON string
basicsmtpauthcreate_instance = BASICSMTPAUTHCREATE.from_json(json)
# print the JSON string representation of the object
print(BASICSMTPAUTHCREATE.to_json())

# convert the object into a dict
basicsmtpauthcreate_dict = basicsmtpauthcreate_instance.to_dict()
# create an instance of BASICSMTPAUTHCREATE from a dict
basicsmtpauthcreate_from_dict = BASICSMTPAUTHCREATE.from_dict(basicsmtpauthcreate_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


