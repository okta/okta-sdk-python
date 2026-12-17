# EntitlementManagementStatusValidationResponse


## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**valid** | **bool** |  | 
**reason_code** | [**EntitlementManagementStatusValidationReason**](EntitlementManagementStatusValidationReason.md) |  | 
**message** | **str** | Human-readable description of the validation failure. | 

## Example

```python
from okta.models.entitlement_management_status_validation_response import EntitlementManagementStatusValidationResponse

# TODO update the JSON string below
json = "{}"
# create an instance of EntitlementManagementStatusValidationResponse from a JSON string
entitlement_management_status_validation_response_instance = EntitlementManagementStatusValidationResponse.from_json(json)
# print the JSON string representation of the object
print(EntitlementManagementStatusValidationResponse.to_json())

# convert the object into a dict
entitlement_management_status_validation_response_dict = entitlement_management_status_validation_response_instance.to_dict()
# create an instance of EntitlementManagementStatusValidationResponse from a dict
entitlement_management_status_validation_response_from_dict = EntitlementManagementStatusValidationResponse.from_dict(entitlement_management_status_validation_response_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


