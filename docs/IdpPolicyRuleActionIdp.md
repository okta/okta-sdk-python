# IdpPolicyRuleActionIdp

Specifies IdP settings

## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**providers** | [**List[IdpPolicyRuleActionProvider]**](IdpPolicyRuleActionProvider.md) | List of configured identity providers that a given rule can route to. Ability to define multiple providers is a part of the Identity Engine. This allows users to choose a provider when they sign in. Contact support for information on the Identity Engine. | [optional] 
**idp_selection_type** | [**IdpSelectionType**](IdpSelectionType.md) |  | [optional] 
**match_criteria** | [**List[IdpPolicyRuleActionMatchCriteria]**](IdpPolicyRuleActionMatchCriteria.md) | Required if &#x60;idpSelectionType&#x60; is set to &#x60;DYNAMIC&#x60; | [optional] 
**should_fall_back_to_okta** | **bool** | &lt;x-lifecycle-container&gt;&lt;x-lifecycle class&#x3D;\&quot;ea\&quot;&gt;&lt;/x-lifecycle&gt; &lt;x-lifecycle class&#x3D;\&quot;oie\&quot;&gt;&lt;/x-lifecycle&gt;&lt;/x-lifecycle-container&gt;Specifies whether to fall back to &#x60;OKTA&#x60; if authentication with the configured identity provider fails | [optional] [default to False]

## Example

```python
from okta.models.idp_policy_rule_action_idp import IdpPolicyRuleActionIdp

# TODO update the JSON string below
json = "{}"
# create an instance of IdpPolicyRuleActionIdp from a JSON string
idp_policy_rule_action_idp_instance = IdpPolicyRuleActionIdp.from_json(json)
# print the JSON string representation of the object
print(IdpPolicyRuleActionIdp.to_json())

# convert the object into a dict
idp_policy_rule_action_idp_dict = idp_policy_rule_action_idp_instance.to_dict()
# create an instance of IdpPolicyRuleActionIdp from a dict
idp_policy_rule_action_idp_from_dict = IdpPolicyRuleActionIdp.from_dict(idp_policy_rule_action_idp_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


