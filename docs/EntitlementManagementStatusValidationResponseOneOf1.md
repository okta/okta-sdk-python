# EntitlementManagementStatusValidationResponseOneOf1

The validation failed and the transition to the requested Entitlement Management state cannot proceed

## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**valid** | **bool** |  | 
**reason_code** | [**EntitlementManagementStatusValidationReason**](EntitlementManagementStatusValidationReason.md) |  | 
**message** | **str** | Human-readable description of the validation failure. | 

## Example

```python
from okta.models.entitlement_management_status_validation_response_one_of1 import EntitlementManagementStatusValidationResponseOneOf1

# TODO update the JSON string below
json = "{}"
# create an instance of EntitlementManagementStatusValidationResponseOneOf1 from a JSON string
entitlement_management_status_validation_response_one_of1_instance = EntitlementManagementStatusValidationResponseOneOf1.from_json(json)
# print the JSON string representation of the object
print(EntitlementManagementStatusValidationResponseOneOf1.to_json())

# convert the object into a dict
entitlement_management_status_validation_response_one_of1_dict = entitlement_management_status_validation_response_one_of1_instance.to_dict()
# create an instance of EntitlementManagementStatusValidationResponseOneOf1 from a dict
entitlement_management_status_validation_response_one_of1_from_dict = EntitlementManagementStatusValidationResponseOneOf1.from_dict(entitlement_management_status_validation_response_one_of1_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


