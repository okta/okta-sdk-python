# AuthenticatorPromotionCooldown

<x-lifecycle-container><x-lifecycle class=\"oie\"></x-lifecycle></x-lifecycle-container>Specifies the cadence between prompts within the promotion period.

## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**duration** | **str** | The ISO 8601 period between prompts. Only month (&#x60;M&#x60;), week (&#x60;W&#x60;), and day (&#x60;D&#x60;) components are allowed (for example, &#x60;P30D&#x60;, &#x60;P2W&#x60;, or &#x60;P1M&#x60;). Year components and time components (hours, minutes, seconds) aren&#39;t permitted: a period that includes a year or time section is rejected even when that section is zero (for example, &#x60;P0Y&#x60;, &#x60;PT0H&#x60;, and &#x60;P1DT0H&#x60; are all invalid). The period must be positive and non-zero (&#x60;P0D&#x60; is invalid); to prompt on every eligible sign-in, use &#x60;type: BY_SIGN_IN&#x60; instead. Required when &#x60;type&#x60; is &#x60;BY_DURATION&#x60; and must be omitted when &#x60;type&#x60; is &#x60;BY_SIGN_IN&#x60;. | [optional] 
**type** | **str** | The cadence driver between prompts.  * &#x60;BY_DURATION&#x60;: Re-prompts after &#x60;duration&#x60; has elapsed since the user&#39;s last skip. * &#x60;BY_SIGN_IN&#x60;: Re-prompts on every eligible sign-in. No &#x60;duration&#x60; is used. | 

## Example

```python
from okta.models.authenticator_promotion_cooldown import AuthenticatorPromotionCooldown

# TODO update the JSON string below
json = "{}"
# create an instance of AuthenticatorPromotionCooldown from a JSON string
authenticator_promotion_cooldown_instance = AuthenticatorPromotionCooldown.from_json(json)
# print the JSON string representation of the object
print(AuthenticatorPromotionCooldown.to_json())

# convert the object into a dict
authenticator_promotion_cooldown_dict = authenticator_promotion_cooldown_instance.to_dict()
# create an instance of AuthenticatorPromotionCooldown from a dict
authenticator_promotion_cooldown_from_dict = AuthenticatorPromotionCooldown.from_dict(authenticator_promotion_cooldown_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


