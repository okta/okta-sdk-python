# BaseEmailServerCreate


## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**alias** | **str** | Human-readable name for your SMTP server | 
**auth_type** | [**SmtpAuthType**](SmtpAuthType.md) |  | 
**enabled** | **bool** | If &#x60;true&#x60;, all email traffic is routed through your SMTP server | 
**host** | **str** | Hostname or IP address of your SMTP server | 
**id** | **str** | ID of your SMTP server | [optional] [readonly] 
**port** | **int** | Port number of your SMTP server | 
**username** | **str** | Username that&#39;s used to access your SMTP server | 

## Example

```python
from okta.models.base_email_server_create import BaseEmailServerCreate

# TODO update the JSON string below
json = "{}"
# create an instance of BaseEmailServerCreate from a JSON string
base_email_server_create_instance = BaseEmailServerCreate.from_json(json)
# print the JSON string representation of the object
print(BaseEmailServerCreate.to_json())

# convert the object into a dict
base_email_server_create_dict = base_email_server_create_instance.to_dict()
# create an instance of BaseEmailServerCreate from a dict
base_email_server_create_from_dict = BaseEmailServerCreate.from_dict(base_email_server_create_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


