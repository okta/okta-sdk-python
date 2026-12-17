# ProvisioningCapability

Provisioning capability configuration with embedded protocol details.  *Protocol validation rule:** - The `actions` parameter is required when `supportedProtocols` is set to `ACTIONS`. 

## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**actions** | [**List[SubmissionAction]**](SubmissionAction.md) | Configuration for the Actions protocol. This parameter is required when &#x60;supportedProtocols&#x60; is set to &#x60;ACTIONS&#x60;. | [optional] 
**capability** | **str** | Provisioning capability identifier | 
**supported_protocols** | **List[str]** | List of supported provisioning protocols | 

## Example

```python
from okta.models.provisioning_capability import ProvisioningCapability

# TODO update the JSON string below
json = "{}"
# create an instance of ProvisioningCapability from a JSON string
provisioning_capability_instance = ProvisioningCapability.from_json(json)
# print the JSON string representation of the object
print(ProvisioningCapability.to_json())

# convert the object into a dict
provisioning_capability_dict = provisioning_capability_instance.to_dict()
# create an instance of ProvisioningCapability from a dict
provisioning_capability_from_dict = ProvisioningCapability.from_dict(provisioning_capability_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


