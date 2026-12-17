# PreRegistrationInlineHook


## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**inline_hook_id** | **str** |  | [optional] 
**scopes** | **List[str]** | Specifies the use cases when the configured pre-registration inline hook is invoked. This property is required when &#x60;preRegistrationInlineHooks&#x60; is set. Include both values to invoke the hook during self-service registration and progressive profiling. | [optional] 

## Example

```python
from okta.models.pre_registration_inline_hook import PreRegistrationInlineHook

# TODO update the JSON string below
json = "{}"
# create an instance of PreRegistrationInlineHook from a JSON string
pre_registration_inline_hook_instance = PreRegistrationInlineHook.from_json(json)
# print the JSON string representation of the object
print(PreRegistrationInlineHook.to_json())

# convert the object into a dict
pre_registration_inline_hook_dict = pre_registration_inline_hook_instance.to_dict()
# create an instance of PreRegistrationInlineHook from a dict
pre_registration_inline_hook_from_dict = PreRegistrationInlineHook.from_dict(pre_registration_inline_hook_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


