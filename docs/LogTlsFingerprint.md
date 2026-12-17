# LogTlsFingerprint

The TLS client fingerprint associated with the event's request

## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**ja4** | **str** | The JA4 TLS client fingerprint hash associated with the event&#39;s request | [optional] [readonly] 

## Example

```python
from okta.models.log_tls_fingerprint import LogTlsFingerprint

# TODO update the JSON string below
json = "{}"
# create an instance of LogTlsFingerprint from a JSON string
log_tls_fingerprint_instance = LogTlsFingerprint.from_json(json)
# print the JSON string representation of the object
print(LogTlsFingerprint.to_json())

# convert the object into a dict
log_tls_fingerprint_dict = log_tls_fingerprint_instance.to_dict()
# create an instance of LogTlsFingerprint from a dict
log_tls_fingerprint_from_dict = LogTlsFingerprint.from_dict(log_tls_fingerprint_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


