# BreachedCredentialProtectionConfiguration

Breached credential protection configuration for the org

## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**detection_method** | [**BreachedCredentialDetectionMethod**](BreachedCredentialDetectionMethod.md) |  | 
**links** | [**LinksSelf**](LinksSelf.md) |  | [optional] 

## Example

```python
from okta.models.breached_credential_protection_configuration import BreachedCredentialProtectionConfiguration

# TODO update the JSON string below
json = "{}"
# create an instance of BreachedCredentialProtectionConfiguration from a JSON string
breached_credential_protection_configuration_instance = BreachedCredentialProtectionConfiguration.from_json(json)
# print the JSON string representation of the object
print(BreachedCredentialProtectionConfiguration.to_json())

# convert the object into a dict
breached_credential_protection_configuration_dict = breached_credential_protection_configuration_instance.to_dict()
# create an instance of BreachedCredentialProtectionConfiguration from a dict
breached_credential_protection_configuration_from_dict = BreachedCredentialProtectionConfiguration.from_dict(breached_credential_protection_configuration_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


