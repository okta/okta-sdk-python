# GracePeriodRequiredSoon

<x-lifecycle-container><x-lifecycle class=\"oie\"></x-lifecycle></x-lifecycle-container>Customizable strings to use with [grace periods](https://developer.okta.com/docs/concepts/policies/#authenticator-enrollment-policies) that are shown on the Sign-In Widget  You can use the `gracePeriodRequiredSoonDescription` string without using either of the custom link strings. However, if you use one of the custom link strings (`gracePeriodRequiredSoonCustomLinkLabel` or `gracePeriodRequiredSoonCustomLinkUrl`), then both are required. 

## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**grace_period_required_soon_custom_link_label** | **str** | The label of the custom link that&#39;s shown on the Sign-In Widget when users are prompted to enroll required authenticators before their grace period ends. | [optional] 
**grace_period_required_soon_custom_link_url** | **str** | The URL for the custom link that&#39;s shown on the Sign-In Widget when users are prompted to enroll required authenticators before their grace period ends. | [optional] 
**grace_period_required_soon_description** | **str** | The description that&#39;s shown on the Sign-In Widget for users who are within an authenticator grace period. This description prompts users to enroll required authenticators before their grace period ends. | [optional] 

## Example

```python
from okta.models.grace_period_required_soon import GracePeriodRequiredSoon

# TODO update the JSON string below
json = "{}"
# create an instance of GracePeriodRequiredSoon from a JSON string
grace_period_required_soon_instance = GracePeriodRequiredSoon.from_json(json)
# print the JSON string representation of the object
print(GracePeriodRequiredSoon.to_json())

# convert the object into a dict
grace_period_required_soon_dict = grace_period_required_soon_instance.to_dict()
# create an instance of GracePeriodRequiredSoon from a dict
grace_period_required_soon_from_dict = GracePeriodRequiredSoon.from_dict(grace_period_required_soon_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


