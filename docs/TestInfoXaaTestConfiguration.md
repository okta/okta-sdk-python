# TestInfoXaaTestConfiguration

Specifies the XAA conformance log test configuration. Up to 4 optional slots are available, one for each SAML or OIDC and Resource or Client app combination. Populate each slot by uploading a conformance log file to the matching [testing endpoint](/openapi/okta-management/management/tags/youroinintegrations#tag/YourOinIntegrations/operation/uploadSubmissionXaaConformanceLog).

## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**saml_resource** | [**XaaConformanceLogSlot**](XaaConformanceLogSlot.md) |  | [optional] 
**saml_requesting** | [**XaaConformanceLogSlot**](XaaConformanceLogSlot.md) |  | [optional] 
**oidc_resource** | [**XaaConformanceLogSlot**](XaaConformanceLogSlot.md) |  | [optional] 
**oidc_requesting** | [**XaaConformanceLogSlot**](XaaConformanceLogSlot.md) |  | [optional] 

## Example

```python
from okta.models.test_info_xaa_test_configuration import TestInfoXaaTestConfiguration

# TODO update the JSON string below
json = "{}"
# create an instance of TestInfoXaaTestConfiguration from a JSON string
test_info_xaa_test_configuration_instance = TestInfoXaaTestConfiguration.from_json(json)
# print the JSON string representation of the object
print(TestInfoXaaTestConfiguration.to_json())

# convert the object into a dict
test_info_xaa_test_configuration_dict = test_info_xaa_test_configuration_instance.to_dict()
# create an instance of TestInfoXaaTestConfiguration from a dict
test_info_xaa_test_configuration_from_dict = TestInfoXaaTestConfiguration.from_dict(test_info_xaa_test_configuration_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


