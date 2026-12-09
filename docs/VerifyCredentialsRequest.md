# VerifyCredentialsRequest

Request body for verifying credentials of a privileged resource. The username is taken from the privileged resource identified by `{id}` in the path; only the password is supplied by the caller.

## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**password** | **str** | Password to authenticate against the downstream application | 

## Example

```python
from okta.models.verify_credentials_request import VerifyCredentialsRequest

# TODO update the JSON string below
json = "{}"
# create an instance of VerifyCredentialsRequest from a JSON string
verify_credentials_request_instance = VerifyCredentialsRequest.from_json(json)
# print the JSON string representation of the object
print(VerifyCredentialsRequest.to_json())

# convert the object into a dict
verify_credentials_request_dict = verify_credentials_request_instance.to_dict()
# create an instance of VerifyCredentialsRequest from a dict
verify_credentials_request_from_dict = VerifyCredentialsRequest.from_dict(verify_credentials_request_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


