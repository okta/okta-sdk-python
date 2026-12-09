# EntitlementsCapability

Entitlements capability configuration with embedded protocol details.  **Protocol validation rule:** - The `actions` parameter is required when `supportedProtocols` is set to `ACTIONS`. 

## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**actions** | [**List[SubmissionAction]**](SubmissionAction.md) | Configuration for the Actions protocol. This parameter is required when &#x60;supportedProtocols&#x60; is set to &#x60;ACTIONS&#x60;. | [optional] 
**capability** | **str** | Entitlements capability identifier | 
**supported_protocols** | **List[str]** | List of supported entitlements protocols | 

## Example

```python
from okta.models.entitlements_capability import EntitlementsCapability

# TODO update the JSON string below
json = "{}"
# create an instance of EntitlementsCapability from a JSON string
entitlements_capability_instance = EntitlementsCapability.from_json(json)
# print the JSON string representation of the object
print(EntitlementsCapability.to_json())

# convert the object into a dict
entitlements_capability_dict = entitlements_capability_instance.to_dict()
# create an instance of EntitlementsCapability from a dict
entitlements_capability_from_dict = EntitlementsCapability.from_dict(entitlements_capability_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


