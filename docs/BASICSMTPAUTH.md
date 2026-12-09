# BASICSMTPAUTH


## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**password** | **str** | The password of the user account that&#39;s used to sign in to your SMTP server | [optional] 

## Example

```python
from okta.models.basicsmtpauth import BASICSMTPAUTH

# TODO update the JSON string below
json = "{}"
# create an instance of BASICSMTPAUTH from a JSON string
basicsmtpauth_instance = BASICSMTPAUTH.from_json(json)
# print the JSON string representation of the object
print(BASICSMTPAUTH.to_json())

# convert the object into a dict
basicsmtpauth_dict = basicsmtpauth_instance.to_dict()
# create an instance of BASICSMTPAUTH from a dict
basicsmtpauth_from_dict = BASICSMTPAUTH.from_dict(basicsmtpauth_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


