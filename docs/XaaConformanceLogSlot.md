# XaaConformanceLogSlot

Specifies the result of an uploaded XAA conformance log file for a testing slot.

## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**conformance_log_result** | **str** | The conformance test result recorded from the uploaded XAA conformance log file | 

## Example

```python
from okta.models.xaa_conformance_log_slot import XaaConformanceLogSlot

# TODO update the JSON string below
json = "{}"
# create an instance of XaaConformanceLogSlot from a JSON string
xaa_conformance_log_slot_instance = XaaConformanceLogSlot.from_json(json)
# print the JSON string representation of the object
print(XaaConformanceLogSlot.to_json())

# convert the object into a dict
xaa_conformance_log_slot_dict = xaa_conformance_log_slot_instance.to_dict()
# create an instance of XaaConformanceLogSlot from a dict
xaa_conformance_log_slot_from_dict = XaaConformanceLogSlot.from_dict(xaa_conformance_log_slot_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


