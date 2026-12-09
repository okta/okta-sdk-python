# GroupRuleEmbedded

This object appears with embedded resources related to the group rule if you use the `expand` query parameter

## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**group_id_to_group_name_map** | **Dict[str, str]** | A mapping of group IDs to group names | [optional] [readonly] 

## Example

```python
from okta.models.group_rule_embedded import GroupRuleEmbedded

# TODO update the JSON string below
json = "{}"
# create an instance of GroupRuleEmbedded from a JSON string
group_rule_embedded_instance = GroupRuleEmbedded.from_json(json)
# print the JSON string representation of the object
print(GroupRuleEmbedded.to_json())

# convert the object into a dict
group_rule_embedded_dict = group_rule_embedded_instance.to_dict()
# create an instance of GroupRuleEmbedded from a dict
group_rule_embedded_from_dict = GroupRuleEmbedded.from_dict(group_rule_embedded_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


