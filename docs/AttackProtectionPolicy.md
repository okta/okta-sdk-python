# AttackProtectionPolicy

<x-lifecycle-container><x-lifecycle class=\"ea\"></x-lifecycle></x-lifecycle-container>Specifies the system policy that contains the rules for protecting an org against bot-driven attacks. Each org has one Attack Protection policy.

## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**conditions** | **str** | Policy conditions aren&#39;t supported for this policy type. | [optional] 

## Example

```python
from okta.models.attack_protection_policy import AttackProtectionPolicy

# TODO update the JSON string below
json = "{}"
# create an instance of AttackProtectionPolicy from a JSON string
attack_protection_policy_instance = AttackProtectionPolicy.from_json(json)
# print the JSON string representation of the object
print(AttackProtectionPolicy.to_json())

# convert the object into a dict
attack_protection_policy_dict = attack_protection_policy_instance.to_dict()
# create an instance of AttackProtectionPolicy from a dict
attack_protection_policy_from_dict = AttackProtectionPolicy.from_dict(attack_protection_policy_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


