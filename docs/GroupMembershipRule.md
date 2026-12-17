# GroupMembershipRule

A reference to a group rule that manages a user's membership in a group

## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**id** | **str** | The ID of the group rule | [optional] [readonly] 
**name** | **str** | The name of the group rule | [optional] [readonly] 

## Example

```python
from okta.models.group_membership_rule import GroupMembershipRule

# TODO update the JSON string below
json = "{}"
# create an instance of GroupMembershipRule from a JSON string
group_membership_rule_instance = GroupMembershipRule.from_json(json)
# print the JSON string representation of the object
print(GroupMembershipRule.to_json())

# convert the object into a dict
group_membership_rule_dict = group_membership_rule_instance.to_dict()
# create an instance of GroupMembershipRule from a dict
group_membership_rule_from_dict = GroupMembershipRule.from_dict(group_membership_rule_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


