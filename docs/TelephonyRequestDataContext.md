# TelephonyRequestDataContext


## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**app** | [**TelephonyRequestDataContextApp**](TelephonyRequestDataContextApp.md) |  | [optional] 
**request** | [**InlineHookRequestObject**](InlineHookRequestObject.md) |  | [optional] 

## Example

```python
from okta.models.telephony_request_data_context import TelephonyRequestDataContext

# TODO update the JSON string below
json = "{}"
# create an instance of TelephonyRequestDataContext from a JSON string
telephony_request_data_context_instance = TelephonyRequestDataContext.from_json(json)
# print the JSON string representation of the object
print(TelephonyRequestDataContext.to_json())

# convert the object into a dict
telephony_request_data_context_dict = telephony_request_data_context_instance.to_dict()
# create an instance of TelephonyRequestDataContext from a dict
telephony_request_data_context_from_dict = TelephonyRequestDataContext.from_dict(telephony_request_data_context_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


