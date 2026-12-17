# IdentityClaimSourcingPolicyRule


## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**actions** | [**IdentityClaimSourcingPolicyRuleAction**](IdentityClaimSourcingPolicyRuleAction.md) |  | [optional] 
**conditions** | **str** | Policy rule conditions aren&#39;t supported for this policy type. | [optional] 

## Example

```python
from okta.models.identity_claim_sourcing_policy_rule import IdentityClaimSourcingPolicyRule

# TODO update the JSON string below
json = "{}"
# create an instance of IdentityClaimSourcingPolicyRule from a JSON string
identity_claim_sourcing_policy_rule_instance = IdentityClaimSourcingPolicyRule.from_json(json)
# print the JSON string representation of the object
print(IdentityClaimSourcingPolicyRule.to_json())

# convert the object into a dict
identity_claim_sourcing_policy_rule_dict = identity_claim_sourcing_policy_rule_instance.to_dict()
# create an instance of IdentityClaimSourcingPolicyRule from a dict
identity_claim_sourcing_policy_rule_from_dict = IdentityClaimSourcingPolicyRule.from_dict(identity_claim_sourcing_policy_rule_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


