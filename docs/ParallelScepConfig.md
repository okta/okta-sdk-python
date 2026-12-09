# ParallelScepConfig

A new SCEP configuration to create against the renewed certificate authority, cloned from an existing one.  For a delegated challenge, Okta overlays `configInfo` on the source configuration's settings rather than replacing them. Omit it entirely to reuse the same Microsoft Entra ID application, including its client secret, which you don't have to re-send. Alternatively, include only the properties you want to change.  `intuneCloudType` is accepted here only when the per-configuration Intune cloud type is enabled for your org. When it isn't, the source configuration's value isn't carried over to the clone either, so the clone falls back to your org's default cloud.

## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**challenge_type** | [**ParallelScepChallengeType**](ParallelScepChallengeType.md) |  | 
**config_info** | [**RegistrationAuthorityConfigInfo**](RegistrationAuthorityConfigInfo.md) |  | [optional] 
**name** | **str** | The name for the new configuration. Give it one that distinguishes it from the source, so the two are easy to tell apart while both are live. | [optional] 
**protocol** | [**RegistrationAuthorityProtocol**](RegistrationAuthorityProtocol.md) |  | 
**source_config_id** | **str** | The ID of the existing configuration to clone. It stays bound to the certificate it&#39;s already on. | 

## Example

```python
from okta.models.parallel_scep_config import ParallelScepConfig

# TODO update the JSON string below
json = "{}"
# create an instance of ParallelScepConfig from a JSON string
parallel_scep_config_instance = ParallelScepConfig.from_json(json)
# print the JSON string representation of the object
print(ParallelScepConfig.to_json())

# convert the object into a dict
parallel_scep_config_dict = parallel_scep_config_instance.to_dict()
# create an instance of ParallelScepConfig from a dict
parallel_scep_config_from_dict = ParallelScepConfig.from_dict(parallel_scep_config_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


