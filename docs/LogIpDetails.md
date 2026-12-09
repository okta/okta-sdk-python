# LogIpDetails

Details about the associated IP address

## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**as_number** | **int** | The [Autonomous system](https://docs.telemetry.mozilla.org/datasets/other/asn_aggregates/reference) number that&#39;s associated with the IP address | [optional] [readonly] 
**as_org** | **str** | The name associated with the Autonomous System Number (ASN) | [optional] [readonly] 
**domain** | **str** | The domain name associated with the IP address | [optional] [readonly] 
**ip_service_categories** | [**List[LogIpServiceCategory]**](LogIpServiceCategory.md) | The associated IP service categories for the IP address | [optional] [readonly] 
**isp** | **str** | The internet service provider associated with the IP address | [optional] [readonly] 

## Example

```python
from okta.models.log_ip_details import LogIpDetails

# TODO update the JSON string below
json = "{}"
# create an instance of LogIpDetails from a JSON string
log_ip_details_instance = LogIpDetails.from_json(json)
# print the JSON string representation of the object
print(LogIpDetails.to_json())

# convert the object into a dict
log_ip_details_dict = log_ip_details_instance.to_dict()
# create an instance of LogIpDetails from a dict
log_ip_details_from_dict = LogIpDetails.from_dict(log_ip_details_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


