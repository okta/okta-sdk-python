# AccessPolicyAllOfEmbedded


## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**resource_type** | **str** | The resource that this policy controls. For the [Okta account management policy](https://developer.okta.com/docs/guides/okta-account-management-policy/main/#example-response), &#x60;END_USER_ACCOUNT_MANAGEMENT&#x60; is returned. For other policies, &#x60;APP&#x60; is returned. | [optional] 

## Example

```python
from okta.models.access_policy_all_of_embedded import AccessPolicyAllOfEmbedded

# TODO update the JSON string below
json = "{}"
# create an instance of AccessPolicyAllOfEmbedded from a JSON string
access_policy_all_of_embedded_instance = AccessPolicyAllOfEmbedded.from_json(json)
# print the JSON string representation of the object
print(AccessPolicyAllOfEmbedded.to_json())

# convert the object into a dict
access_policy_all_of_embedded_dict = access_policy_all_of_embedded_instance.to_dict()
# create an instance of AccessPolicyAllOfEmbedded from a dict
access_policy_all_of_embedded_from_dict = AccessPolicyAllOfEmbedded.from_dict(access_policy_all_of_embedded_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


