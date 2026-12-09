# DbscRefreshResponse


## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**credentials** | [**List[DbscCredential]**](DbscCredential.md) |  | [readonly] 
**refresh_url** | **str** | URL to call for cookie refresh | [readonly] 
**scope** | [**DbscScope**](DbscScope.md) |  | 
**session_identifier** | **str** | The session identifier for this DBSC binding | [readonly] 

## Example

```python
from okta.models.dbsc_refresh_response import DbscRefreshResponse

# TODO update the JSON string below
json = "{}"
# create an instance of DbscRefreshResponse from a JSON string
dbsc_refresh_response_instance = DbscRefreshResponse.from_json(json)
# print the JSON string representation of the object
print(DbscRefreshResponse.to_json())

# convert the object into a dict
dbsc_refresh_response_dict = dbsc_refresh_response_instance.to_dict()
# create an instance of DbscRefreshResponse from a dict
dbsc_refresh_response_from_dict = DbscRefreshResponse.from_dict(dbsc_refresh_response_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


