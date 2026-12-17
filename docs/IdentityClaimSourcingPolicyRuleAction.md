# IdentityClaimSourcingPolicyRuleAction

<x-lifecycle-container><x-lifecycle class=\"ea\"></x-lifecycle> <x-lifecycle class=\"oie\"></x-lifecycle></x-lifecycle-container>Specifies actions to be taken, or operations that may be allowed, if the rule conditions are satisfied

## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**claim_sourcing** | [**IdentityClaimSourcingPolicyRuleActionClaimSourcing**](IdentityClaimSourcingPolicyRuleActionClaimSourcing.md) |  | [optional] 

## Example

```python
from okta.models.identity_claim_sourcing_policy_rule_action import IdentityClaimSourcingPolicyRuleAction

# TODO update the JSON string below
json = "{}"
# create an instance of IdentityClaimSourcingPolicyRuleAction from a JSON string
identity_claim_sourcing_policy_rule_action_instance = IdentityClaimSourcingPolicyRuleAction.from_json(json)
# print the JSON string representation of the object
print(IdentityClaimSourcingPolicyRuleAction.to_json())

# convert the object into a dict
identity_claim_sourcing_policy_rule_action_dict = identity_claim_sourcing_policy_rule_action_instance.to_dict()
# create an instance of IdentityClaimSourcingPolicyRuleAction from a dict
identity_claim_sourcing_policy_rule_action_from_dict = IdentityClaimSourcingPolicyRuleAction.from_dict(identity_claim_sourcing_policy_rule_action_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


