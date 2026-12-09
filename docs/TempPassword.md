# TempPassword


## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**temp_password** | **str** | A temporary password that the user can sign in with. This is only returned when expiring a password with a temporary password. | [optional] [readonly] 

## Example

```python
from okta.models.temp_password import TempPassword

# TODO update the JSON string below
json = "{}"
# create an instance of TempPassword from a JSON string
temp_password_instance = TempPassword.from_json(json)
# print the JSON string representation of the object
print(TempPassword.to_json())

# convert the object into a dict
temp_password_dict = temp_password_instance.to_dict()
# create an instance of TempPassword from a dict
temp_password_from_dict = TempPassword.from_dict(temp_password_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


