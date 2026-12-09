# RegistrationAuthorityList

A collection of registration authority configurations

## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**data** | [**List[RegistrationAuthority]**](RegistrationAuthority.md) | The configurations, grouped by the certificate they&#39;re bound to, newest certificate first | [optional] 

## Example

```python
from okta.models.registration_authority_list import RegistrationAuthorityList

# TODO update the JSON string below
json = "{}"
# create an instance of RegistrationAuthorityList from a JSON string
registration_authority_list_instance = RegistrationAuthorityList.from_json(json)
# print the JSON string representation of the object
print(RegistrationAuthorityList.to_json())

# convert the object into a dict
registration_authority_list_dict = registration_authority_list_instance.to_dict()
# create an instance of RegistrationAuthorityList from a dict
registration_authority_list_from_dict = RegistrationAuthorityList.from_dict(registration_authority_list_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


