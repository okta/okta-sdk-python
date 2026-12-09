# BreachedCredentialProtectionConfigurationRequest

Request body for updating the breached credential protection configuration

## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**detection_method** | [**BreachedCredentialDetectionMethod**](BreachedCredentialDetectionMethod.md) |  | 

## Example

```python
from okta.models.breached_credential_protection_configuration_request import BreachedCredentialProtectionConfigurationRequest

# TODO update the JSON string below
json = "{}"
# create an instance of BreachedCredentialProtectionConfigurationRequest from a JSON string
breached_credential_protection_configuration_request_instance = BreachedCredentialProtectionConfigurationRequest.from_json(json)
# print the JSON string representation of the object
print(BreachedCredentialProtectionConfigurationRequest.to_json())

# convert the object into a dict
breached_credential_protection_configuration_request_dict = breached_credential_protection_configuration_request_instance.to_dict()
# create an instance of BreachedCredentialProtectionConfigurationRequest from a dict
breached_credential_protection_configuration_request_from_dict = BreachedCredentialProtectionConfigurationRequest.from_dict(breached_credential_protection_configuration_request_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


