# IdentityClaimSourcingPolicyRuleActionClaimSourcing

Specifies the settings for the identity claims sourcing policy rule

## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**redirect_type** | **str** | The redirect method that&#39;s used to select an IdP for claims sourcing during re-authentication. &#x60;IDP_DISCOVERY&#x60; is the only supported value and routes through the org&#39;s IdP discovery policy. | 
**refresh** | [**IdentityClaimSourcingPolicyRuleActionClaimSourcingRefresh**](IdentityClaimSourcingPolicyRuleActionClaimSourcingRefresh.md) |  | [optional] 

## Example

```python
from okta.models.identity_claim_sourcing_policy_rule_action_claim_sourcing import IdentityClaimSourcingPolicyRuleActionClaimSourcing

# TODO update the JSON string below
json = "{}"
# create an instance of IdentityClaimSourcingPolicyRuleActionClaimSourcing from a JSON string
identity_claim_sourcing_policy_rule_action_claim_sourcing_instance = IdentityClaimSourcingPolicyRuleActionClaimSourcing.from_json(json)
# print the JSON string representation of the object
print(IdentityClaimSourcingPolicyRuleActionClaimSourcing.to_json())

# convert the object into a dict
identity_claim_sourcing_policy_rule_action_claim_sourcing_dict = identity_claim_sourcing_policy_rule_action_claim_sourcing_instance.to_dict()
# create an instance of IdentityClaimSourcingPolicyRuleActionClaimSourcing from a dict
identity_claim_sourcing_policy_rule_action_claim_sourcing_from_dict = IdentityClaimSourcingPolicyRuleActionClaimSourcing.from_dict(identity_claim_sourcing_policy_rule_action_claim_sourcing_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


