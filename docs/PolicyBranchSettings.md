# PolicyBranchSettings

<x-lifecycle-container><x-lifecycle class=\"ea\"></x-lifecycle> <x-lifecycle class=\"oie\"></x-lifecycle></x-lifecycle-container>Settings for a policy branch

## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**monitoring** | [**PolicyBranchMonitoringSettings**](PolicyBranchMonitoringSettings.md) |  | [optional] 

## Example

```python
from okta.models.policy_branch_settings import PolicyBranchSettings

# TODO update the JSON string below
json = "{}"
# create an instance of PolicyBranchSettings from a JSON string
policy_branch_settings_instance = PolicyBranchSettings.from_json(json)
# print the JSON string representation of the object
print(PolicyBranchSettings.to_json())

# convert the object into a dict
policy_branch_settings_dict = policy_branch_settings_instance.to_dict()
# create an instance of PolicyBranchSettings from a dict
policy_branch_settings_from_dict = PolicyBranchSettings.from_dict(policy_branch_settings_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


