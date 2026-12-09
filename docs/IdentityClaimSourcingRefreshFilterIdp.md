# IdentityClaimSourcingRefreshFilterIdp

<x-lifecycle-container><x-lifecycle class=\"ea\"></x-lifecycle> <x-lifecycle class=\"oie\"></x-lifecycle></x-lifecycle-container>An IdP in an identity claims sourcing re-authentication filter

## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**id** | **str** | The IdP ID | [optional] 
**name** | **str** | The IdP name | [optional] 

## Example

```python
from okta.models.identity_claim_sourcing_refresh_filter_idp import IdentityClaimSourcingRefreshFilterIdp

# TODO update the JSON string below
json = "{}"
# create an instance of IdentityClaimSourcingRefreshFilterIdp from a JSON string
identity_claim_sourcing_refresh_filter_idp_instance = IdentityClaimSourcingRefreshFilterIdp.from_json(json)
# print the JSON string representation of the object
print(IdentityClaimSourcingRefreshFilterIdp.to_json())

# convert the object into a dict
identity_claim_sourcing_refresh_filter_idp_dict = identity_claim_sourcing_refresh_filter_idp_instance.to_dict()
# create an instance of IdentityClaimSourcingRefreshFilterIdp from a dict
identity_claim_sourcing_refresh_filter_idp_from_dict = IdentityClaimSourcingRefreshFilterIdp.from_dict(identity_claim_sourcing_refresh_filter_idp_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


