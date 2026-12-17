# DbscCredential


## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**attributes** | **str** | Cookie attributes | [readonly] 
**name** | **str** | Cookie name | [readonly] 
**type** | **str** | Credential type | [readonly] 

## Example

```python
from okta.models.dbsc_credential import DbscCredential

# TODO update the JSON string below
json = "{}"
# create an instance of DbscCredential from a JSON string
dbsc_credential_instance = DbscCredential.from_json(json)
# print the JSON string representation of the object
print(DbscCredential.to_json())

# convert the object into a dict
dbsc_credential_dict = dbsc_credential_instance.to_dict()
# create an instance of DbscCredential from a dict
dbsc_credential_from_dict = DbscCredential.from_dict(dbsc_credential_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


