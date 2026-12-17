# RegistrationAuthority

A registration authority (RA) configuration — the SCEP endpoint that mobile device management software enrolls devices against

## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**aki** | **str** | The authority key identifier of the RA certificate — the &#x60;ski&#x60; of the CA certificate that signed it. After a rollover or a parallel renewal, this is the renewed CA&#39;s &#x60;ski&#x60;. | [optional] [readonly] 
**authority_instance_id** | **str** | The stable identifier of the certificate authority this configuration belongs to | [optional] [readonly] 
**ca_expiration_date** | **datetime** | Timestamp when the CA certificate bound to this configuration expires. It&#39;s resolved from the configuration&#39;s own &#x60;aki&#x60;, so configurations under one authority can report different expiries after a renewal. | [optional] [readonly] 
**challenge_type** | [**RegistrationAuthorityChallengeType**](RegistrationAuthorityChallengeType.md) |  | [optional] 
**config_info** | [**RegistrationAuthorityConfigInfo**](RegistrationAuthorityConfigInfo.md) |  | [optional] 
**created_date** | **datetime** | Timestamp when the object was created | [optional] [readonly] 
**id** | **str** | The ID of the configuration. It&#39;s the &#x60;raId&#x60; segment of the SCEP enrollment URL, and the value you pass to a renewal. | [optional] [readonly] 
**last_updated_date** | **datetime** | Timestamp when the object was last updated | [optional] [readonly] 
**name** | **str** | The name of the configuration | [optional] 
**protocol** | [**RegistrationAuthorityProtocol**](RegistrationAuthorityProtocol.md) |  | [optional] 
**scep_url** | **str** | The SCEP enrollment URL to put into your MDM software&#39;s profile. It&#39;s built from &#x60;authorityInstanceId&#x60; rather than from a certificate, so a renewal never changes it. | [optional] [readonly] 
**ski** | **str** | The subject key identifier of the RA certificate, in uppercase hexadecimal | [optional] [readonly] 
**source_config_id** | **str** | The ID of the configuration this one was cloned from, on a configuration created by a parallel renewal. Absent on every other configuration. | [optional] [readonly] 
**status** | [**RegistrationAuthorityStatus**](RegistrationAuthorityStatus.md) |  | [optional] 

## Example

```python
from okta.models.registration_authority import RegistrationAuthority

# TODO update the JSON string below
json = "{}"
# create an instance of RegistrationAuthority from a JSON string
registration_authority_instance = RegistrationAuthority.from_json(json)
# print the JSON string representation of the object
print(RegistrationAuthority.to_json())

# convert the object into a dict
registration_authority_dict = registration_authority_instance.to_dict()
# create an instance of RegistrationAuthority from a dict
registration_authority_from_dict = RegistrationAuthority.from_dict(registration_authority_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


