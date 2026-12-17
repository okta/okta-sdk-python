# IdentityClaimSourcingRefreshFallback

<x-lifecycle-container><x-lifecycle class=\"ea\"></x-lifecycle> <x-lifecycle class=\"oie\"></x-lifecycle></x-lifecycle-container>Specifies what happens if the re-authentication destination isn't available. For example, if the pinned IdP isn't active or no routing rule selects an IdP, then users re-authenticate with the fallback IdP. It's only supported when `refresh.redirectType` is `SPECIFIC` or `IDP_DISCOVERY`.

## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**redirect_type** | [**IdentityClaimSourcingRefreshFallbackRedirectType**](IdentityClaimSourcingRefreshFallbackRedirectType.md) |  | 

## Example

```python
from okta.models.identity_claim_sourcing_refresh_fallback import IdentityClaimSourcingRefreshFallback

# TODO update the JSON string below
json = "{}"
# create an instance of IdentityClaimSourcingRefreshFallback from a JSON string
identity_claim_sourcing_refresh_fallback_instance = IdentityClaimSourcingRefreshFallback.from_json(json)
# print the JSON string representation of the object
print(IdentityClaimSourcingRefreshFallback.to_json())

# convert the object into a dict
identity_claim_sourcing_refresh_fallback_dict = identity_claim_sourcing_refresh_fallback_instance.to_dict()
# create an instance of IdentityClaimSourcingRefreshFallback from a dict
identity_claim_sourcing_refresh_fallback_from_dict = IdentityClaimSourcingRefreshFallback.from_dict(identity_claim_sourcing_refresh_fallback_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


