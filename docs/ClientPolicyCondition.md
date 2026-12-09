# ClientPolicyCondition

Specifies which clients are included in the policy

## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**cimd** | [**List[CimdClientCondition]**](CimdClientCondition.md) | &lt;x-lifecycle-container&gt;&lt;x-lifecycle class&#x3D;\&quot;oie\&quot;&gt;&lt;/x-lifecycle&gt;&lt;/x-lifecycle-container&gt;The CIMD-registered apps or AI agents to include in the policy, identified by type and ID | [optional] 
**include** | **List[str]** | Which clients are included in the policy | [optional] 

## Example

```python
from okta.models.client_policy_condition import ClientPolicyCondition

# TODO update the JSON string below
json = "{}"
# create an instance of ClientPolicyCondition from a JSON string
client_policy_condition_instance = ClientPolicyCondition.from_json(json)
# print the JSON string representation of the object
print(ClientPolicyCondition.to_json())

# convert the object into a dict
client_policy_condition_dict = client_policy_condition_instance.to_dict()
# create an instance of ClientPolicyCondition from a dict
client_policy_condition_from_dict = ClientPolicyCondition.from_dict(client_policy_condition_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


