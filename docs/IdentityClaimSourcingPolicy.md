# IdentityClaimSourcingPolicy


## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**conditions** | **str** | Policy conditions aren&#39;t supported for this policy type. | [optional] 

## Example

```python
from okta.models.identity_claim_sourcing_policy import IdentityClaimSourcingPolicy

# TODO update the JSON string below
json = "{}"
# create an instance of IdentityClaimSourcingPolicy from a JSON string
identity_claim_sourcing_policy_instance = IdentityClaimSourcingPolicy.from_json(json)
# print the JSON string representation of the object
print(IdentityClaimSourcingPolicy.to_json())

# convert the object into a dict
identity_claim_sourcing_policy_dict = identity_claim_sourcing_policy_instance.to_dict()
# create an instance of IdentityClaimSourcingPolicy from a dict
identity_claim_sourcing_policy_from_dict = IdentityClaimSourcingPolicy.from_dict(identity_claim_sourcing_policy_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


