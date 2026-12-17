# TestInstance

A subset of properties for the app instance that's used for testing in the OIN Submission Tester. The response may include additional undocumented properties.

## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**created** | **datetime** | Timestamp when the app instance was created | [optional] [readonly] 
**features** | **List[str]** | Provisioning and lifecycle features enabled on the app instance. Values correspond to the same feature set as &#x60;Application.features&#x60; — see [Application Features](/openapi/okta-management/management/tags/applicationfeatures/). | [optional] [readonly] 
**id** | **str** | Unique ID for the app instance | [optional] [readonly] 
**label** | **str** | Display label for the app instance | [optional] [readonly] 
**last_updated** | **datetime** | Timestamp when the app instance was last updated | [optional] [readonly] 
**name** | **str** | Name of the app integration used to create this instance | [optional] [readonly] 
**sign_on_mode** | **str** | Sign-on mode configured for the app instance | [optional] [readonly] 
**status** | **str** | Status of the app instance | [optional] [readonly] 
**system_initiated_logout_enabled** | **bool** | Whether system-initiated logout is enabled for the app instance | [optional] [readonly] 
**links** | [**TestInstanceLinks**](TestInstanceLinks.md) |  | [optional] 

## Example

```python
from okta.models.test_instance import TestInstance

# TODO update the JSON string below
json = "{}"
# create an instance of TestInstance from a JSON string
test_instance_instance = TestInstance.from_json(json)
# print the JSON string representation of the object
print(TestInstance.to_json())

# convert the object into a dict
test_instance_dict = test_instance_instance.to_dict()
# create an instance of TestInstance from a dict
test_instance_from_dict = TestInstance.from_dict(test_instance_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


