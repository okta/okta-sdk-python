# ClientUpdatePolicy


## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**conditions** | **str** | Policy conditions aren&#39;t supported for this policy type. | [optional] 

## Example

```python
from okta.models.client_update_policy import ClientUpdatePolicy

# TODO update the JSON string below
json = "{}"
# create an instance of ClientUpdatePolicy from a JSON string
client_update_policy_instance = ClientUpdatePolicy.from_json(json)
# print the JSON string representation of the object
print(ClientUpdatePolicy.to_json())

# convert the object into a dict
client_update_policy_dict = client_update_policy_instance.to_dict()
# create an instance of ClientUpdatePolicy from a dict
client_update_policy_from_dict = ClientUpdatePolicy.from_dict(client_update_policy_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


