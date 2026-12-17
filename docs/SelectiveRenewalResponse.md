# SelectiveRenewalResponse

The certificate the authority renewed onto, and what happened to each SCEP configuration named in the request

## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**new_parallel_configs** | [**List[RegistrationAuthority]**](RegistrationAuthority.md) | The configurations created against the renewed certificate, each naming the configuration it was cloned from in its own &#x60;sourceConfigId&#x60;. Empty if the request asked for none. | [optional] 
**renewed_certificate** | [**CertificateAuthorityCertificate**](CertificateAuthorityCertificate.md) |  | [optional] 
**rolled_over_configs** | [**List[RegistrationAuthority]**](RegistrationAuthority.md) | The configurations now bound to the renewed certificate. Empty if the request rolled none over. | [optional] 

## Example

```python
from okta.models.selective_renewal_response import SelectiveRenewalResponse

# TODO update the JSON string below
json = "{}"
# create an instance of SelectiveRenewalResponse from a JSON string
selective_renewal_response_instance = SelectiveRenewalResponse.from_json(json)
# print the JSON string representation of the object
print(SelectiveRenewalResponse.to_json())

# convert the object into a dict
selective_renewal_response_dict = selective_renewal_response_instance.to_dict()
# create an instance of SelectiveRenewalResponse from a dict
selective_renewal_response_from_dict = SelectiveRenewalResponse.from_dict(selective_renewal_response_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


