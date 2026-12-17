# CimdRequirementEntry

A single requirement entry specifying the type and value of a metadata constraint applied to matching CIMD clients

## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**requirement_type** | [**CimdRequirementType**](CimdRequirementType.md) |  | 
**requirement_value** | **str** | An [Okta Expression Language](https://developer.okta.com/docs/reference/okta-expression-language/) expression that Okta evaluates against the client&#39;s fetched CIMD. The expression must evaluate to a boolean. When the expression returns &#x60;false&#x60;, Okta rejects the client&#39;s authorization request. | 

## Example

```python
from okta.models.cimd_requirement_entry import CimdRequirementEntry

# TODO update the JSON string below
json = "{}"
# create an instance of CimdRequirementEntry from a JSON string
cimd_requirement_entry_instance = CimdRequirementEntry.from_json(json)
# print the JSON string representation of the object
print(CimdRequirementEntry.to_json())

# convert the object into a dict
cimd_requirement_entry_dict = cimd_requirement_entry_instance.to_dict()
# create an instance of CimdRequirementEntry from a dict
cimd_requirement_entry_from_dict = CimdRequirementEntry.from_dict(cimd_requirement_entry_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


