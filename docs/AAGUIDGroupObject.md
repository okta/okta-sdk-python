# AAGUIDGroupObject


## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**aaguids** | **List[str]** | A list of YubiKey hardware FIDO2 AAGUIDs. The available [AAGUIDs](https://support.yubico.com/hc/en-us/articles/360016648959-YubiKey-Hardware-FIDO2-AAGUIDs) are provided by the FIDO Alliance Metadata Service. | [optional] 
**match_on_aaguid_alone** | **bool** | &lt;x-lifecycle-container&gt;&lt;x-lifecycle class&#x3D;\&quot;ea\&quot;&gt;&lt;/x-lifecycle&gt;&lt;/x-lifecycle-container&gt;Indicates whether authenticators in the group can be enrolled based on their AAGUID alone, without a trusted attestation certificate. When you set it as &#x60;true&#x60;, users can enroll an authenticator from the group in either of these cases:  * The authenticator is an internal platform authenticator that doesn&#39;t provide an attestation certificate. An internal platform authenticator is built into the device, such as Windows Hello or Touch ID. * The authenticator provides a self-signed attestation, and its FIDO Metadata Service (MDS) entry defines it as the &#x60;basic_surrogate&#x60; attestation type.  You can&#39;t set &#x60;certBasedAttestationValidation&#x60; to &#x60;true&#x60; while any group has &#x60;matchOnAaguidAlone&#x60; set to &#x60;true&#x60;.  &gt; **Note:** This property is part of the **Match AAGUID groups on AAGUID alone for FIDO2 (WebAuthn) Authenticators** feature, a [self-service Early Access (EA)](https://developer.okta.com/docs/concepts/feature-lifecycle-management/#self-service-features) feature. See [Manage Early Access and Beta features](https://help.okta.com/okta_help.htm?id&#x3D;ext_secur_manage_ea_bata) to enable the feature. | [optional] [default to False]
**name** | **str** | A name to identify the group of YubiKey hardware FIDO2 AAGUIDs | [optional] 

## Example

```python
from okta.models.aaguid_group_object import AAGUIDGroupObject

# TODO update the JSON string below
json = "{}"
# create an instance of AAGUIDGroupObject from a JSON string
aaguid_group_object_instance = AAGUIDGroupObject.from_json(json)
# print the JSON string representation of the object
print(AAGUIDGroupObject.to_json())

# convert the object into a dict
aaguid_group_object_dict = aaguid_group_object_instance.to_dict()
# create an instance of AAGUIDGroupObject from a dict
aaguid_group_object_from_dict = AAGUIDGroupObject.from_dict(aaguid_group_object_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


