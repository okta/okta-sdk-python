# IdentityProviderPolicyBinding

<x-lifecycle-container><x-lifecycle class=\"ea\"></x-lifecycle></x-lifecycle-container>Maps a certificate policy OID to the AMR values that Okta includes when it evaluates the app sign-in policy for a user who signs in with a certificate containing that OID

## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**amr** | [**List[IdentityProviderPolicyBindingAmr]**](IdentityProviderPolicyBindingAmr.md) | The AMR values that Okta includes when it evaluates the app sign-in policy for a user who signs in with a certificate that contains the OID in &#x60;identifier&#x60; | 
**identifier** | **str** | The certificate policy OID in dotted-decimal notation | 

## Example

```python
from okta.models.identity_provider_policy_binding import IdentityProviderPolicyBinding

# TODO update the JSON string below
json = "{}"
# create an instance of IdentityProviderPolicyBinding from a JSON string
identity_provider_policy_binding_instance = IdentityProviderPolicyBinding.from_json(json)
# print the JSON string representation of the object
print(IdentityProviderPolicyBinding.to_json())

# convert the object into a dict
identity_provider_policy_binding_dict = identity_provider_policy_binding_instance.to_dict()
# create an instance of IdentityProviderPolicyBinding from a dict
identity_provider_policy_binding_from_dict = IdentityProviderPolicyBinding.from_dict(identity_provider_policy_binding_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


