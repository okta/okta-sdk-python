# IdentityClaimSourcingPolicyRuleActionClaimSourcingRefreshFilter

Filter which IdPs are available to use for re-authentication. * For `FIXED`, use `include`, `exclude`, or both. The same IdP can't appear in both lists, or more than once in a list. * For `SPECIFIC`, `include` must contain exactly one active IdP that supports SSO. `exclude` isn't supported. * For `IDP_DISCOVERY`, `exclude` isn't supported.

## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**include** | [**List[IdentityClaimSourcingRefreshFilterIdp]**](IdentityClaimSourcingRefreshFilterIdp.md) | List of IdPs that can be used for re-authentication. When you set &#x60;SPECIFIC&#x60; as the &#x60;redirectType&#x60;, this array determines the one IdP that users re-authenticate with. | [optional] 
**exclude** | [**List[IdentityClaimSourcingRefreshFilterIdp]**](IdentityClaimSourcingRefreshFilterIdp.md) | List of IdPs that are excluded for re-authentication. It&#39;s only supported when &#x60;redirectType&#x60; is &#x60;FIXED&#x60;. | [optional] 

## Example

```python
from okta.models.identity_claim_sourcing_policy_rule_action_claim_sourcing_refresh_filter import IdentityClaimSourcingPolicyRuleActionClaimSourcingRefreshFilter

# TODO update the JSON string below
json = "{}"
# create an instance of IdentityClaimSourcingPolicyRuleActionClaimSourcingRefreshFilter from a JSON string
identity_claim_sourcing_policy_rule_action_claim_sourcing_refresh_filter_instance = IdentityClaimSourcingPolicyRuleActionClaimSourcingRefreshFilter.from_json(json)
# print the JSON string representation of the object
print(IdentityClaimSourcingPolicyRuleActionClaimSourcingRefreshFilter.to_json())

# convert the object into a dict
identity_claim_sourcing_policy_rule_action_claim_sourcing_refresh_filter_dict = identity_claim_sourcing_policy_rule_action_claim_sourcing_refresh_filter_instance.to_dict()
# create an instance of IdentityClaimSourcingPolicyRuleActionClaimSourcingRefreshFilter from a dict
identity_claim_sourcing_policy_rule_action_claim_sourcing_refresh_filter_from_dict = IdentityClaimSourcingPolicyRuleActionClaimSourcingRefreshFilter.from_dict(identity_claim_sourcing_policy_rule_action_claim_sourcing_refresh_filter_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


