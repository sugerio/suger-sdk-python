# SugerOnBehalfRegistration


## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**confirmation** | [**SugerOnBehalfConfirmation**](SugerOnBehalfConfirmation.md) | Confirmation is the partner&#39;s decision. It gates Close Won. | [optional] 
**pending_partner_input** | [**SugerCoSellPartnerInput**](SugerCoSellPartnerInput.md) | PendingPartnerInput is the partner&#39;s side of the deal as the ISV entered it — attribution role, commission terms, deal-value visibility.  On an ordinary co-sell these live on the partner&#39;s OWN copy, and the Seller copy deliberately carries none (the data-separation invariant in create_referral.go). Here the partner copy does not exist until they confirm, so the values are parked here rather than written onto the Seller copy — which would break that invariant and leak partner terms into every Seller-side read path. Confirmation moves them onto the partner copy it creates, and the review page reads them from here to show the partner the terms they are agreeing to. | [optional] 
**registered_by_user_id** | **str** | RegisteredByUserID is the ISV user who performed the registration. | [optional] 
**registered_by_user_name** | **str** | RegisteredByUserName is denormalized for display so the attribution line survives the user being removed and rendering needs no user lookup. Same rationale as SugerInvitedByInfo.OrganizationName. | [optional] 
**registration_source** | [**SugerRegistrationSource**](SugerRegistrationSource.md) | RegistrationSource names the surface that created the row. | [optional] 

## Example

```python
from suger_sdk_python.models.suger_on_behalf_registration import SugerOnBehalfRegistration

# TODO update the JSON string below
json = "{}"
# create an instance of SugerOnBehalfRegistration from a JSON string
suger_on_behalf_registration_instance = SugerOnBehalfRegistration.from_json(json)
# print the JSON string representation of the object
print(SugerOnBehalfRegistration.to_json())

# convert the object into a dict
suger_on_behalf_registration_dict = suger_on_behalf_registration_instance.to_dict()
# create an instance of SugerOnBehalfRegistration from a dict
suger_on_behalf_registration_from_dict = SugerOnBehalfRegistration.from_dict(suger_on_behalf_registration_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


