# OSAccountEmbedded

Embedded resources related to the OS account

## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**account_linked_enrollments** | [**List[AccountLinkedEnrollment]**](AccountLinkedEnrollment.md) | Enrollments linked to this OS account | [optional] 
**users** | [**List[User]**](User.md) | Users associated with this OS account | [optional] 

## Example

```python
from okta.models.os_account_embedded import OSAccountEmbedded

# TODO update the JSON string below
json = "{}"
# create an instance of OSAccountEmbedded from a JSON string
os_account_embedded_instance = OSAccountEmbedded.from_json(json)
# print the JSON string representation of the object
print(OSAccountEmbedded.to_json())

# convert the object into a dict
os_account_embedded_dict = os_account_embedded_instance.to_dict()
# create an instance of OSAccountEmbedded from a dict
os_account_embedded_from_dict = OSAccountEmbedded.from_dict(os_account_embedded_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


