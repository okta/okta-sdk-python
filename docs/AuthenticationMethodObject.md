# AuthenticationMethodObject


## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**id** | **str** | &lt;x-lifecycle-container&gt;&lt;x-lifecycle class&#x3D;\&quot;oie\&quot;&gt;&lt;/x-lifecycle&gt;&lt;/x-lifecycle-container&gt;Authenticator ID | [optional] 
**key** | **str** | A label that identifies the authenticator.   &gt; &lt;x-lifecycle class&#x3D;\&quot;ea\&quot;&gt;&lt;/x-lifecycle&gt; **Note:** When the Flexible Okta Verify authenticator configuration feature is enabled, &#x60;okta_verify&#x60; is no longer accepted. Use &#x60;okta_verify_totp&#x60;, &#x60;okta_verify_push&#x60;, or &#x60;okta_verify_fastpass&#x60; instead. | 
**method** | **str** | Specifies the method used for the authenticator | [optional] 

## Example

```python
from okta.models.authentication_method_object import AuthenticationMethodObject

# TODO update the JSON string below
json = "{}"
# create an instance of AuthenticationMethodObject from a JSON string
authentication_method_object_instance = AuthenticationMethodObject.from_json(json)
# print the JSON string representation of the object
print(AuthenticationMethodObject.to_json())

# convert the object into a dict
authentication_method_object_dict = authentication_method_object_instance.to_dict()
# create an instance of AuthenticationMethodObject from a dict
authentication_method_object_from_dict = AuthenticationMethodObject.from_dict(authentication_method_object_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


