# GetDRStatus200Response


## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**status** | [**List[DRStatusItem]**](DRStatusItem.md) | List of domains and their disaster recovery status | [optional] 

## Example

```python
from okta.models.get_dr_status200_response import GetDRStatus200Response

# TODO update the JSON string below
json = "{}"
# create an instance of GetDRStatus200Response from a JSON string
get_dr_status200_response_instance = GetDRStatus200Response.from_json(json)
# print the JSON string representation of the object
print(GetDRStatus200Response.to_json())

# convert the object into a dict
get_dr_status200_response_dict = get_dr_status200_response_instance.to_dict()
# create an instance of GetDRStatus200Response from a dict
get_dr_status200_response_from_dict = GetDRStatus200Response.from_dict(get_dr_status200_response_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


