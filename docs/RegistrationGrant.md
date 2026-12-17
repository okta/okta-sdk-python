# RegistrationGrant


## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**consumed_at** | **datetime** | Timestamp when the grant was consumed. Omitted until it&#39;s consumed. | [optional] [readonly] 
**created** | **datetime** | Timestamp when the grant was created | [optional] [readonly] 
**created_by** | **str** | ID of the admin who created the grant | [optional] [readonly] 
**grant_type** | [**RegistrationGrantType**](RegistrationGrantType.md) |  | [optional] 
**id** | **str** | Unique identifier for the registration grant | [optional] [readonly] 
**registration_secret_id** | **str** | ID of the registration secret used for this grant | [optional] 
**status** | [**RegistrationGrantStatus**](RegistrationGrantStatus.md) |  | [optional] 

## Example

```python
from okta.models.registration_grant import RegistrationGrant

# TODO update the JSON string below
json = "{}"
# create an instance of RegistrationGrant from a JSON string
registration_grant_instance = RegistrationGrant.from_json(json)
# print the JSON string representation of the object
print(RegistrationGrant.to_json())

# convert the object into a dict
registration_grant_dict = registration_grant_instance.to_dict()
# create an instance of RegistrationGrant from a dict
registration_grant_from_dict = RegistrationGrant.from_dict(registration_grant_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


