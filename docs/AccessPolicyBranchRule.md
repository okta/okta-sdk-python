# AccessPolicyBranchRule

<x-lifecycle-container><x-lifecycle class=\"ea\"></x-lifecycle> <x-lifecycle class=\"oie\"></x-lifecycle></x-lifecycle-container>An app sign-in policy rule within a policy branch

## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**actions** | [**AccessPolicyRuleActions**](AccessPolicyRuleActions.md) |  | [optional] 
**branch_information** | [**AccessPolicyBranchRuleBranchInformation**](AccessPolicyBranchRuleBranchInformation.md) |  | [optional] 
**conditions** | [**AccessPolicyRuleConditions**](AccessPolicyRuleConditions.md) |  | [optional] 
**created** | **datetime** | Timestamp when the policy branch rule was created | [optional] [readonly] 
**id** | **str** | Identifier for the rule | [optional] [readonly] 
**last_updated** | **datetime** | Timestamp when the policy branch rule was last modified | [optional] [readonly] 
**name** | **str** | Name of the rule | [optional] 
**priority** | **int** | Priority of the rule | [optional] 
**status** | [**LifecycleStatus**](LifecycleStatus.md) |  | [optional] 
**system** | **bool** | Specifies whether Okta created the policy rule (&#x60;system&#x3D;true&#x60;). You can&#39;t delete policy rules that have &#x60;system&#x60; set to &#x60;true&#x60;. | [optional] [default to False]
**type** | **str** | Policy rule type. Branch rules are only supported for &#x60;ACCESS_POLICY&#x60; policies. | [optional] 
**links** | [**PolicyBranchRuleLinks**](PolicyBranchRuleLinks.md) |  | [optional] 

## Example

```python
from okta.models.access_policy_branch_rule import AccessPolicyBranchRule

# TODO update the JSON string below
json = "{}"
# create an instance of AccessPolicyBranchRule from a JSON string
access_policy_branch_rule_instance = AccessPolicyBranchRule.from_json(json)
# print the JSON string representation of the object
print(AccessPolicyBranchRule.to_json())

# convert the object into a dict
access_policy_branch_rule_dict = access_policy_branch_rule_instance.to_dict()
# create an instance of AccessPolicyBranchRule from a dict
access_policy_branch_rule_from_dict = AccessPolicyBranchRule.from_dict(access_policy_branch_rule_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


