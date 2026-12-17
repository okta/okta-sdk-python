# UserIdentificationPolicy

<x-lifecycle-container><x-lifecycle class=\"oie\"></x-lifecycle></x-lifecycle-container>Represents a User Identification Policy. Create, update and delete operations aren't supported at the policy level. Policy conditions aren't supported; conditions are evaluated at the rule level only. Use the Rules API to manage individual rules for this policy type.

## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**conditions** | **str** | Policy conditions aren&#39;t supported for this policy type. | [optional] 

## Example

```python
from okta.models.user_identification_policy import UserIdentificationPolicy

# TODO update the JSON string below
json = "{}"
# create an instance of UserIdentificationPolicy from a JSON string
user_identification_policy_instance = UserIdentificationPolicy.from_json(json)
# print the JSON string representation of the object
print(UserIdentificationPolicy.to_json())

# convert the object into a dict
user_identification_policy_dict = user_identification_policy_instance.to_dict()
# create an instance of UserIdentificationPolicy from a dict
user_identification_policy_from_dict = UserIdentificationPolicy.from_dict(user_identification_policy_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


