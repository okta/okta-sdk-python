# DbscScope


## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**include_site** | **bool** | Whether to include subdomains in the binding scope (&#x60;false&#x60; &#x3D; exact origin only, &#x60;true&#x60; &#x3D; includes subdomains) | [readonly] 
**origin** | **str** | The origin URL for which the DBSC binding is valid | [readonly] 

## Example

```python
from okta.models.dbsc_scope import DbscScope

# TODO update the JSON string below
json = "{}"
# create an instance of DbscScope from a JSON string
dbsc_scope_instance = DbscScope.from_json(json)
# print the JSON string representation of the object
print(DbscScope.to_json())

# convert the object into a dict
dbsc_scope_dict = dbsc_scope_instance.to_dict()
# create an instance of DbscScope from a dict
dbsc_scope_from_dict = DbscScope.from_dict(dbsc_scope_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


