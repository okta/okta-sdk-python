# AuthorizationServerPolicyRuleXaaIdpCondition

<x-lifecycle-container><x-lifecycle class=\"oie\"></x-lifecycle></x-lifecycle-container>Specifies the identity providers (IdPs) that can be used for Cross App Access (XAA) when the rule is evaluated

## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**idp_ids** | **List[str]** | IDs of the IdPs that are allowed. It&#39;s required when &#x60;provider&#x60; is set as &#x60;SPECIFIC_IDP&#x60;. | [optional] 
**provider** | [**XaaSupportedIdentityProviderType**](XaaSupportedIdentityProviderType.md) |  | [optional] 

## Example

```python
from okta.models.authorization_server_policy_rule_xaa_idp_condition import AuthorizationServerPolicyRuleXaaIdpCondition

# TODO update the JSON string below
json = "{}"
# create an instance of AuthorizationServerPolicyRuleXaaIdpCondition from a JSON string
authorization_server_policy_rule_xaa_idp_condition_instance = AuthorizationServerPolicyRuleXaaIdpCondition.from_json(json)
# print the JSON string representation of the object
print(AuthorizationServerPolicyRuleXaaIdpCondition.to_json())

# convert the object into a dict
authorization_server_policy_rule_xaa_idp_condition_dict = authorization_server_policy_rule_xaa_idp_condition_instance.to_dict()
# create an instance of AuthorizationServerPolicyRuleXaaIdpCondition from a dict
authorization_server_policy_rule_xaa_idp_condition_from_dict = AuthorizationServerPolicyRuleXaaIdpCondition.from_dict(authorization_server_policy_rule_xaa_idp_condition_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


