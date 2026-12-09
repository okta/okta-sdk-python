# IdentityClaimSourcingPolicyRuleActionClaimSourcingRefresh

Specifies how identity claims are refreshed from the IdP when re-authentication occurs

## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**redirect_type** | **str** | The redirect type for re-authentication | 
**filter** | [**IdentityClaimSourcingPolicyRuleActionClaimSourcingRefreshFilter**](IdentityClaimSourcingPolicyRuleActionClaimSourcingRefreshFilter.md) |  | [optional] 
**fallback** | [**IdentityClaimSourcingRefreshFallback**](IdentityClaimSourcingRefreshFallback.md) |  | [optional] 

## Example

```python
from okta.models.identity_claim_sourcing_policy_rule_action_claim_sourcing_refresh import IdentityClaimSourcingPolicyRuleActionClaimSourcingRefresh

# TODO update the JSON string below
json = "{}"
# create an instance of IdentityClaimSourcingPolicyRuleActionClaimSourcingRefresh from a JSON string
identity_claim_sourcing_policy_rule_action_claim_sourcing_refresh_instance = IdentityClaimSourcingPolicyRuleActionClaimSourcingRefresh.from_json(json)
# print the JSON string representation of the object
print(IdentityClaimSourcingPolicyRuleActionClaimSourcingRefresh.to_json())

# convert the object into a dict
identity_claim_sourcing_policy_rule_action_claim_sourcing_refresh_dict = identity_claim_sourcing_policy_rule_action_claim_sourcing_refresh_instance.to_dict()
# create an instance of IdentityClaimSourcingPolicyRuleActionClaimSourcingRefresh from a dict
identity_claim_sourcing_policy_rule_action_claim_sourcing_refresh_from_dict = IdentityClaimSourcingPolicyRuleActionClaimSourcingRefresh.from_dict(identity_claim_sourcing_policy_rule_action_claim_sourcing_refresh_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


