# ApiServiceCapability

API Service capability configuration with embedded protocol details

## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**capability** | **str** | API Service capability identifier | 
**supported_protocols** | **List[str]** | List of supported protocols | 

## Example

```python
from okta.models.api_service_capability import ApiServiceCapability

# TODO update the JSON string below
json = "{}"
# create an instance of ApiServiceCapability from a JSON string
api_service_capability_instance = ApiServiceCapability.from_json(json)
# print the JSON string representation of the object
print(ApiServiceCapability.to_json())

# convert the object into a dict
api_service_capability_dict = api_service_capability_instance.to_dict()
# create an instance of ApiServiceCapability from a dict
api_service_capability_from_dict = ApiServiceCapability.from_dict(api_service_capability_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


