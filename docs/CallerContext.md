# CallerContext


## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**managed_app** | **bool** | Indicates whether the calling application is managed. This condition can only be applied to ANDROID device assurance policies and requires its parent rule to include both the &#x60;registered&#x60; and &#x60;managed&#x60; conditions. | [optional] 

## Example

```python
from okta.models.caller_context import CallerContext

# TODO update the JSON string below
json = "{}"
# create an instance of CallerContext from a JSON string
caller_context_instance = CallerContext.from_json(json)
# print the JSON string representation of the object
print(CallerContext.to_json())

# convert the object into a dict
caller_context_dict = caller_context_instance.to_dict()
# create an instance of CallerContext from a dict
caller_context_from_dict = CallerContext.from_dict(caller_context_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


