# PolicyBranchMonitoringSettings

<x-lifecycle-container><x-lifecycle class=\"ea\"></x-lifecycle> <x-lifecycle class=\"oie\"></x-lifecycle></x-lifecycle-container>Monitoring settings for a policy branch. Monitoring can only be enabled for `STAGED` branches. Monitoring is disabled when the branch is promoted to `LIVE`, reverted to `DRAFT`, or when the monitoring period expires.

## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**expiry** | **datetime** | The date and time when monitoring expires (ISO 8601 format). The maximum monitoring duration is 28 days. You can enable a new monitoring period for a &#x60;STAGED&#x60; branch at anytime. | [optional] 

## Example

```python
from okta.models.policy_branch_monitoring_settings import PolicyBranchMonitoringSettings

# TODO update the JSON string below
json = "{}"
# create an instance of PolicyBranchMonitoringSettings from a JSON string
policy_branch_monitoring_settings_instance = PolicyBranchMonitoringSettings.from_json(json)
# print the JSON string representation of the object
print(PolicyBranchMonitoringSettings.to_json())

# convert the object into a dict
policy_branch_monitoring_settings_dict = policy_branch_monitoring_settings_instance.to_dict()
# create an instance of PolicyBranchMonitoringSettings from a dict
policy_branch_monitoring_settings_from_dict = PolicyBranchMonitoringSettings.from_dict(policy_branch_monitoring_settings_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


