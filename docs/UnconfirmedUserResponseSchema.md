# UnconfirmedUserResponseSchema


## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**users** | [**List[UnconfirmedUserResponseSchemaUsersInner]**](UnconfirmedUserResponseSchemaUsersInner.md) |  | 

## Example

```python
from okta.models.unconfirmed_user_response_schema import UnconfirmedUserResponseSchema

# TODO update the JSON string below
json = "{}"
# create an instance of UnconfirmedUserResponseSchema from a JSON string
unconfirmed_user_response_schema_instance = UnconfirmedUserResponseSchema.from_json(json)
# print the JSON string representation of the object
print(UnconfirmedUserResponseSchema.to_json())

# convert the object into a dict
unconfirmed_user_response_schema_dict = unconfirmed_user_response_schema_instance.to_dict()
# create an instance of UnconfirmedUserResponseSchema from a dict
unconfirmed_user_response_schema_from_dict = UnconfirmedUserResponseSchema.from_dict(unconfirmed_user_response_schema_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


