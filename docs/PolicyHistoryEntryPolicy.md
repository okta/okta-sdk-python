# PolicyHistoryEntryPolicy

<x-lifecycle-container><x-lifecycle class=\"ea\"></x-lifecycle> <x-lifecycle class=\"oie\"></x-lifecycle></x-lifecycle-container>The policy branch snapshot, without branch-specific information or navigation links

## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**conditions** | **str** | Policy conditions aren&#39;t supported for &#x60;ACCESS_POLICY&#x60;. Conditions are applied at the rule level. | [optional] 
**created** | **datetime** | Timestamp when the policy branch was created | [optional] [readonly] 
**description** | **str** | Description of the policy | [optional] 
**id** | **str** | Identifier of the policy | [optional] [readonly] 
**last_updated** | **datetime** | Timestamp when the policy branch was last modified | [optional] [readonly] 
**name** | **str** | Name of the policy | [optional] 
**priority** | **int** | Specifies the order in which this policy is evaluated in relation to the other policies | [optional] 
**status** | [**LifecycleStatus**](LifecycleStatus.md) |  | [optional] 
**system** | **bool** | Specifies whether Okta created the policy | [optional] [default to False]
**type** | **str** | Policy type. Branching is only supported for &#x60;ACCESS_POLICY&#x60; policies. | [optional] 

## Example

```python
from okta.models.policy_history_entry_policy import PolicyHistoryEntryPolicy

# TODO update the JSON string below
json = "{}"
# create an instance of PolicyHistoryEntryPolicy from a JSON string
policy_history_entry_policy_instance = PolicyHistoryEntryPolicy.from_json(json)
# print the JSON string representation of the object
print(PolicyHistoryEntryPolicy.to_json())

# convert the object into a dict
policy_history_entry_policy_dict = policy_history_entry_policy_instance.to_dict()
# create an instance of PolicyHistoryEntryPolicy from a dict
policy_history_entry_policy_from_dict = PolicyHistoryEntryPolicy.from_dict(policy_history_entry_policy_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


