# OfflineFactorProfile

Profile details for an offline factor. The returned properties depend on the factor `type`, and the object is empty for factor types that have no additional detail.

## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**serial_number** | **str** | Serial number of the factor&#39;s hardware. Only returned for &#x60;SECURITY_KEY&#x60; factors. | [optional] 

## Example

```python
from okta.models.offline_factor_profile import OfflineFactorProfile

# TODO update the JSON string below
json = "{}"
# create an instance of OfflineFactorProfile from a JSON string
offline_factor_profile_instance = OfflineFactorProfile.from_json(json)
# print the JSON string representation of the object
print(OfflineFactorProfile.to_json())

# convert the object into a dict
offline_factor_profile_dict = offline_factor_profile_instance.to_dict()
# create an instance of OfflineFactorProfile from a dict
offline_factor_profile_from_dict = OfflineFactorProfile.from_dict(offline_factor_profile_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


