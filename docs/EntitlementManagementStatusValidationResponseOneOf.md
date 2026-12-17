# EntitlementManagementStatusValidationResponseOneOf

The validation was successful and the transition to the requested Entitlement Management state can proceed

## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**valid** | **bool** |  | 

## Example

```python
from okta.models.entitlement_management_status_validation_response_one_of import EntitlementManagementStatusValidationResponseOneOf

# TODO update the JSON string below
json = "{}"
# create an instance of EntitlementManagementStatusValidationResponseOneOf from a JSON string
entitlement_management_status_validation_response_one_of_instance = EntitlementManagementStatusValidationResponseOneOf.from_json(json)
# print the JSON string representation of the object
print(EntitlementManagementStatusValidationResponseOneOf.to_json())

# convert the object into a dict
entitlement_management_status_validation_response_one_of_dict = entitlement_management_status_validation_response_one_of_instance.to_dict()
# create an instance of EntitlementManagementStatusValidationResponseOneOf from a dict
entitlement_management_status_validation_response_one_of_from_dict = EntitlementManagementStatusValidationResponseOneOf.from_dict(entitlement_management_status_validation_response_one_of_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


