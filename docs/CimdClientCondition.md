# CimdClientCondition

<x-lifecycle-container><x-lifecycle class=\"oie\"></x-lifecycle></x-lifecycle-container>Identifies a CIMD-registered app or AI agent to match against a client in a policy condition

## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**match_type** | [**CimdMatchType**](CimdMatchType.md) |  | [optional] 
**value** | **str** | The ID of the app or agent to match, based on &#x60;matchType&#x60;. For &#x60;APP&#x60;, this is the app instance ID. For &#x60;AGENT&#x60;, this is the AI agent ID. | [optional] 

## Example

```python
from okta.models.cimd_client_condition import CimdClientCondition

# TODO update the JSON string below
json = "{}"
# create an instance of CimdClientCondition from a JSON string
cimd_client_condition_instance = CimdClientCondition.from_json(json)
# print the JSON string representation of the object
print(CimdClientCondition.to_json())

# convert the object into a dict
cimd_client_condition_dict = cimd_client_condition_instance.to_dict()
# create an instance of CimdClientCondition from a dict
cimd_client_condition_from_dict = CimdClientCondition.from_dict(cimd_client_condition_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


