# TestInfoApiServiceTestConfiguration

Details required to test the API service integration

## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**scope_explanation** | **str** | Specifies the justification for each OAuth 2.0 scope required for the API service integration to function, specially with write access. This information helps the operations team understand the integration and test it effectively. | [optional] 

## Example

```python
from okta.models.test_info_api_service_test_configuration import TestInfoApiServiceTestConfiguration

# TODO update the JSON string below
json = "{}"
# create an instance of TestInfoApiServiceTestConfiguration from a JSON string
test_info_api_service_test_configuration_instance = TestInfoApiServiceTestConfiguration.from_json(json)
# print the JSON string representation of the object
print(TestInfoApiServiceTestConfiguration.to_json())

# convert the object into a dict
test_info_api_service_test_configuration_dict = test_info_api_service_test_configuration_instance.to_dict()
# create an instance of TestInfoApiServiceTestConfiguration from a dict
test_info_api_service_test_configuration_from_dict = TestInfoApiServiceTestConfiguration.from_dict(test_info_api_service_test_configuration_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


