# IntegrationCapability


## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**description** | **str** | Description of the integration capability | [optional] 
**help_url** | **str** | URL to the help documentation for the integration capability | [optional] 
**id** | **str** | Unique identifier for the integration capability | [optional] 
**name** | **str** | Name of the integration capability | [optional] 
**release_date** | **datetime** | The date when the integration capability was released | [optional] [readonly] 
**status** | **str** | Status of the integration capability | [optional] 

## Example

```python
from okta.models.integration_capability import IntegrationCapability

# TODO update the JSON string below
json = "{}"
# create an instance of IntegrationCapability from a JSON string
integration_capability_instance = IntegrationCapability.from_json(json)
# print the JSON string representation of the object
print(IntegrationCapability.to_json())

# convert the object into a dict
integration_capability_dict = integration_capability_instance.to_dict()
# create an instance of IntegrationCapability from a dict
integration_capability_from_dict = IntegrationCapability.from_dict(integration_capability_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


