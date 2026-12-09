# PolicyHistoryEntry

<x-lifecycle-container><x-lifecycle class=\"ea\"></x-lifecycle> <x-lifecycle class=\"oie\"></x-lifecycle></x-lifecycle-container>A previously live policy branch in the history

## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**id** | **str** | The ID of the policy branch (from &#x60;branchInformation.id&#x60;) | [optional] [readonly] 
**policy** | [**PolicyHistoryEntryPolicy**](PolicyHistoryEntryPolicy.md) |  | [optional] 
**links** | [**PolicyHistoryLinks**](PolicyHistoryLinks.md) |  | [optional] 

## Example

```python
from okta.models.policy_history_entry import PolicyHistoryEntry

# TODO update the JSON string below
json = "{}"
# create an instance of PolicyHistoryEntry from a JSON string
policy_history_entry_instance = PolicyHistoryEntry.from_json(json)
# print the JSON string representation of the object
print(PolicyHistoryEntry.to_json())

# convert the object into a dict
policy_history_entry_dict = policy_history_entry_instance.to_dict()
# create an instance of PolicyHistoryEntry from a dict
policy_history_entry_from_dict = PolicyHistoryEntry.from_dict(policy_history_entry_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


