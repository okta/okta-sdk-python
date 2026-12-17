# BySkipCountAuthenticatorGracePeriod


## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**skip_count** | **int** | The number of times the user can skip enrolling the corresponding authenticator before it becomes mandatory | [optional] 

## Example

```python
from okta.models.by_skip_count_authenticator_grace_period import BySkipCountAuthenticatorGracePeriod

# TODO update the JSON string below
json = "{}"
# create an instance of BySkipCountAuthenticatorGracePeriod from a JSON string
by_skip_count_authenticator_grace_period_instance = BySkipCountAuthenticatorGracePeriod.from_json(json)
# print the JSON string representation of the object
print(BySkipCountAuthenticatorGracePeriod.to_json())

# convert the object into a dict
by_skip_count_authenticator_grace_period_dict = by_skip_count_authenticator_grace_period_instance.to_dict()
# create an instance of BySkipCountAuthenticatorGracePeriod from a dict
by_skip_count_authenticator_grace_period_from_dict = BySkipCountAuthenticatorGracePeriod.from_dict(by_skip_count_authenticator_grace_period_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


