# CimdClientEntity

Represents a CIMD client entity, which defines rules for matching incoming CIMD clients by client ID pattern and optionally enforcing metadata requirements

## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**bindings** | [**List[CimdClientEntityBindingRequest]**](CimdClientEntityBindingRequest.md) | Optional list of bindings to create alongside the CIMD client entity | [optional] 
**client_id_match_pattern** | **str** | The client ID match pattern. * For the &#x60;EXACT&#x60; strategy, this is a single CIMD client ID URL that&#39;s stored in normalized form (lowercase and with the trailing slash removed). * For the &#x60;REGEX&#x60; strategy, this is a regular expression (regex) evaluated against the client&#39;s &#x60;client_id&#x60; URL. | 
**client_id_match_strategy** | [**CimdClientIdMatchStrategy**](CimdClientIdMatchStrategy.md) |  | 
**created** | **datetime** | Timestamp when the object was created | [optional] [readonly] 
**description** | **str** | Description of the CIMD client entity | [optional] 
**id** | **str** | Unique identifier of the CIMD client entity | [optional] [readonly] 
**last_updated** | **datetime** | Timestamp when the object was last updated | [optional] [readonly] 
**metadata_requirements_id** | **str** | The ID of a [CIMD requirement](https://developer.okta.com/docs/api/openapi/okta-management/management/tag/CimdDocumentRequirements/) that Okta evaluates against the metadata document of any CIMD client this entity matches. If any requirement fails, Okta rejects the client&#39;s authorization request. | [optional] 
**name** | **str** | Human-readable name of the CIMD client entity | 
**priority** | **int** | Determines the evaluation order when multiple &#x60;REGEX&#x60;-strategy client entities can match the same &#x60;client_id&#x60; URL. You must have a value for &#x60;priority&#x60; if you use a &#x60;REGEX&#x60; matching strategy and the value must be unique across all &#x60;REGEX&#x60;-strategy client entities in the org. For example, only one &#x60;REGEX&#x60;-strategy client entity can have a priority of &#x60;0&#x60;, only one can have a priority of &#x60;1&#x60;, and so on.  If you use the &#x60;EXACT&#x60; strategy, &#x60;priority&#x60; must be null.  When a &#x60;client_id&#x60; URL matches more than one &#x60;REGEX&#x60;-strategy client entity, Okta evaluates client entities from lowest to highest priority value and stops at the first match. Okta applies the matching client entity&#39;s configuration, including any associated document requirements, to the authorization request. | [optional] 
**embedded** | [**CimdClientEntityEmbedded**](CimdClientEntityEmbedded.md) |  | [optional] 
**links** | [**CimdClientEntityLinks**](CimdClientEntityLinks.md) |  | [optional] 

## Example

```python
from okta.models.cimd_client_entity import CimdClientEntity

# TODO update the JSON string below
json = "{}"
# create an instance of CimdClientEntity from a JSON string
cimd_client_entity_instance = CimdClientEntity.from_json(json)
# print the JSON string representation of the object
print(CimdClientEntity.to_json())

# convert the object into a dict
cimd_client_entity_dict = cimd_client_entity_instance.to_dict()
# create an instance of CimdClientEntity from a dict
cimd_client_entity_from_dict = CimdClientEntity.from_dict(cimd_client_entity_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


