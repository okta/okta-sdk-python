# WebAuthnSettingResidentKeyRequirement

Resident key requirement setting. Okta recommends using only `REQUIRED` or `DISCOURAGED` to make the requirement preference explicit. Using `PREFERRED` can sometimes lead to unpredictable behavior depending on the client platform and authenticator capabilities.  > **Note:** You can't set `residentKeyRequirement` to `DISCOURAGED` while any user identification policy rule has [`passkey.showSignInButton`](https://developer.okta.com/docs/api/openapi/okta-management/management/tags/policy/other/createpolicyrule#other/createpolicyrule/t=request&path=&d=12/actions/useridentification/settings/securitymethods/passkey/showsigninbutton) set to `ALWAYS`.

## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------

[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


