# PolicyHistoryLinks


## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**rollback** | [**HrefObject**](HrefObject.md) |  | [optional] 
**rules** | [**HrefObject**](HrefObject.md) |  | [optional] 
**var_self** | [**HrefObjectSelfLink**](HrefObjectSelfLink.md) |  | [optional] 

## Example

```python
from okta.models.policy_history_links import PolicyHistoryLinks

# TODO update the JSON string below
json = "{}"
# create an instance of PolicyHistoryLinks from a JSON string
policy_history_links_instance = PolicyHistoryLinks.from_json(json)
# print the JSON string representation of the object
print(PolicyHistoryLinks.to_json())

# convert the object into a dict
policy_history_links_dict = policy_history_links_instance.to_dict()
# create an instance of PolicyHistoryLinks from a dict
policy_history_links_from_dict = PolicyHistoryLinks.from_dict(policy_history_links_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


