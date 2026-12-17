# OktaVerifyPayload

Payload data for the OktaVerify provider

## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**client_version** | **str** | The version of the Okta Verify client | [optional] 
**last_updated** | **datetime** | Timestamp when the client instance was last updated | [optional] [readonly] 

## Example

```python
from okta.models.okta_verify_payload import OktaVerifyPayload

# TODO update the JSON string below
json = "{}"
# create an instance of OktaVerifyPayload from a JSON string
okta_verify_payload_instance = OktaVerifyPayload.from_json(json)
# print the JSON string representation of the object
print(OktaVerifyPayload.to_json())

# convert the object into a dict
okta_verify_payload_dict = okta_verify_payload_instance.to_dict()
# create an instance of OktaVerifyPayload from a dict
okta_verify_payload_from_dict = OktaVerifyPayload.from_dict(okta_verify_payload_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


