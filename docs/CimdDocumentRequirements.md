# CimdDocumentRequirements

Defines a named set of metadata requirements that CIMD clients matching a CIMD client entity must satisfy

## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**created** | **datetime** | Timestamp when the object was created | [optional] [readonly] 
**description** | **str** | Description of the CIMD requirement | [optional] 
**id** | **str** | Unique identifier for the CIMD requirement | [optional] [readonly] 
**last_updated** | **datetime** | Timestamp when the object was last updated | [optional] [readonly] 
**name** | **str** | Human-readable name for the CIMD requirement | 
**requirements** | [**List[CimdRequirementEntry]**](CimdRequirementEntry.md) | List of requirement entries. Currently, you can only have one entry. | 
**links** | [**LinksSelf**](LinksSelf.md) |  | [optional] 

## Example

```python
from okta.models.cimd_document_requirements import CimdDocumentRequirements

# TODO update the JSON string below
json = "{}"
# create an instance of CimdDocumentRequirements from a JSON string
cimd_document_requirements_instance = CimdDocumentRequirements.from_json(json)
# print the JSON string representation of the object
print(CimdDocumentRequirements.to_json())

# convert the object into a dict
cimd_document_requirements_dict = cimd_document_requirements_instance.to_dict()
# create an instance of CimdDocumentRequirements from a dict
cimd_document_requirements_from_dict = CimdDocumentRequirements.from_dict(cimd_document_requirements_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


