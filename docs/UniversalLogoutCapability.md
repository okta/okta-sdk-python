# UniversalLogoutCapability

Universal Logout capability configuration with embedded protocol details.  **Protocol validation rule:** - The `actions` parameter is required when `supportedProtocols` is set to `ACTIONS`. 

## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**actions** | [**List[SubmissionAction]**](SubmissionAction.md) | Configuration for the Actions protocol. This parameter is required when &#x60;supportedProtocols&#x60; is set to &#x60;ACTIONS&#x60;. | [optional] 
**capability** | **str** | Universal Logout capability identifier | 
**supported_protocols** | **List[str]** | List of supported logout protocols | 

## Example

```python
from okta.models.universal_logout_capability import UniversalLogoutCapability

# TODO update the JSON string below
json = "{}"
# create an instance of UniversalLogoutCapability from a JSON string
universal_logout_capability_instance = UniversalLogoutCapability.from_json(json)
# print the JSON string representation of the object
print(UniversalLogoutCapability.to_json())

# convert the object into a dict
universal_logout_capability_dict = universal_logout_capability_instance.to_dict()
# create an instance of UniversalLogoutCapability from a dict
universal_logout_capability_from_dict = UniversalLogoutCapability.from_dict(universal_logout_capability_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


