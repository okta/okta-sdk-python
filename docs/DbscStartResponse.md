# DbscStartResponse


## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**credentials** | [**List[DbscCredential]**](DbscCredential.md) |  | [readonly] 
**refresh_url** | **str** | URL to call for cookie refresh | [readonly] 
**scope** | [**DbscScope**](DbscScope.md) |  | 
**session_identifier** | **str** | The session identifier for this DBSC binding. Use this value in the &#x60;Sec-Secure-Session-Id&#x60; header for refresh requests. | [readonly] 

## Example

```python
from okta.models.dbsc_start_response import DbscStartResponse

# TODO update the JSON string below
json = "{}"
# create an instance of DbscStartResponse from a JSON string
dbsc_start_response_instance = DbscStartResponse.from_json(json)
# print the JSON string representation of the object
print(DbscStartResponse.to_json())

# convert the object into a dict
dbsc_start_response_dict = dbsc_start_response_instance.to_dict()
# create an instance of DbscStartResponse from a dict
dbsc_start_response_from_dict = DbscStartResponse.from_dict(dbsc_start_response_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


