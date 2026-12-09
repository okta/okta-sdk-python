# Office365ClientCondition

Specifies the Office 365 client types to include in the condition

## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**include** | [**List[Office365ClientType]**](Office365ClientType.md) | List of Office 365 client types to match | [optional] 

## Example

```python
from okta.models.office365_client_condition import Office365ClientCondition

# TODO update the JSON string below
json = "{}"
# create an instance of Office365ClientCondition from a JSON string
office365_client_condition_instance = Office365ClientCondition.from_json(json)
# print the JSON string representation of the object
print(Office365ClientCondition.to_json())

# convert the object into a dict
office365_client_condition_dict = office365_client_condition_instance.to_dict()
# create an instance of Office365ClientCondition from a dict
office365_client_condition_from_dict = Office365ClientCondition.from_dict(office365_client_condition_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


