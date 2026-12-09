# SpiffeTrustDomainRegistration

Represents a SPIFFE trust domain registration, which binds a SPIFFE trust domain to the HTTPS endpoint that serves its JWK bundle. Workloads whose SPIFFE IDs belong to the registered trust domain can authenticate against your Okta org using SPIFFE JWT-SVIDs, with signing keys fetched from the registered `bundleUrl`.

## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**bundle_url** | **str** | HTTPS URL of the SPIFFE bundle endpoint that serves the trust domain&#39;s JWK Set. Okta fetches this URL on demand to resolve the signing keys for incoming SPIFFE JWT-SVID client assertions. | 
**created** | **datetime** | Timestamp when the registration was created | [optional] [readonly] 
**id** | **str** | Unique identifier of the SPIFFE trust domain registration | [optional] [readonly] 
**last_updated** | **datetime** | Timestamp when the registration was last updated | [optional] [readonly] 
**trust_domain** | **str** | The trust domain of a workload&#39;s SPIFFE ID. For example, in the SPIFFE ID &#x60;spiffe://example.org/payments-service&#x60;, the trust domain is &#x60;example.org&#x60;. The trust domain is immutable after creation; use the DELETE endpoint and create a new registration if the trust domain changes. | 

## Example

```python
from okta.models.spiffe_trust_domain_registration import SpiffeTrustDomainRegistration

# TODO update the JSON string below
json = "{}"
# create an instance of SpiffeTrustDomainRegistration from a JSON string
spiffe_trust_domain_registration_instance = SpiffeTrustDomainRegistration.from_json(json)
# print the JSON string representation of the object
print(SpiffeTrustDomainRegistration.to_json())

# convert the object into a dict
spiffe_trust_domain_registration_dict = spiffe_trust_domain_registration_instance.to_dict()
# create an instance of SpiffeTrustDomainRegistration from a dict
spiffe_trust_domain_registration_from_dict = SpiffeTrustDomainRegistration.from_dict(spiffe_trust_domain_registration_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


