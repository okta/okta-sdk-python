# LogIpServiceCategory

Describes the IP service category associated with an IP.

## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**is_anonymous** | **bool** | Indicates whether the service is an anonymizer | [optional] [readonly] 
**operator** | **str** | The name of the associated operator | [optional] [readonly] 
**type** | **str** | The type of service provided from this IP address | [optional] [readonly] 

## Example

```python
from okta.models.log_ip_service_category import LogIpServiceCategory

# TODO update the JSON string below
json = "{}"
# create an instance of LogIpServiceCategory from a JSON string
log_ip_service_category_instance = LogIpServiceCategory.from_json(json)
# print the JSON string representation of the object
print(LogIpServiceCategory.to_json())

# convert the object into a dict
log_ip_service_category_dict = log_ip_service_category_instance.to_dict()
# create an instance of LogIpServiceCategory from a dict
log_ip_service_category_from_dict = LogIpServiceCategory.from_dict(log_ip_service_category_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


