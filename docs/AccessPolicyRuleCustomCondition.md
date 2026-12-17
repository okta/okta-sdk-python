# AccessPolicyRuleCustomCondition

Specifies [Okta Expression Language](https://developer.okta.com/docs/reference/okta-expression-language-in-identity-engine/) expressions

## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**condition** | **str** | The Okta Expression Language expression to evaluate.   &gt; &lt;x-lifecycle class&#x3D;\&quot;ea\&quot;&gt;&lt;/x-lifecycle&gt; **Note:** When the Flexible Okta Verify authenticator configuration feature is enabled, &#x60;okta_verify&#x60; in expressions such as &#x60;accessRequest.authenticator.key &#x3D;&#x3D; &#39;okta_verify&#39;&#x60; is no longer accepted. Use &#x60;okta_verify_totp&#x60;, &#x60;okta_verify_push&#x60;, or &#x60;okta_verify_fastpass&#x60; instead. | 

## Example

```python
from okta.models.access_policy_rule_custom_condition import AccessPolicyRuleCustomCondition

# TODO update the JSON string below
json = "{}"
# create an instance of AccessPolicyRuleCustomCondition from a JSON string
access_policy_rule_custom_condition_instance = AccessPolicyRuleCustomCondition.from_json(json)
# print the JSON string representation of the object
print(AccessPolicyRuleCustomCondition.to_json())

# convert the object into a dict
access_policy_rule_custom_condition_dict = access_policy_rule_custom_condition_instance.to_dict()
# create an instance of AccessPolicyRuleCustomCondition from a dict
access_policy_rule_custom_condition_from_dict = AccessPolicyRuleCustomCondition.from_dict(access_policy_rule_custom_condition_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


