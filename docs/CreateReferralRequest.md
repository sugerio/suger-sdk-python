# CreateReferralRequest


## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**attributes** | **object** |  | [optional] 
**call_to_action** | **str** |  | [optional] 
**campaign_id** | **str** |  | [optional] 
**consent** | [**MicrosoftPartnerReferralConsent**](MicrosoftPartnerReferralConsent.md) |  | [optional] 
**contract** | [**MicrosoftPartnerReferralContract**](MicrosoftPartnerReferralContract.md) | Contract fields from deal registration, populated by field mapping. NOT sent to Microsoft API directly (MicrosoftPartnerReferral has no Contract field, so this is dropped during PrepareReferralRequests conversion). | [optional] 
**customer_profile** | [**MicrosoftPartnerReferralProfile**](MicrosoftPartnerReferralProfile.md) |  | [optional] 
**deal_type** | [**DealType**](DealType.md) |  | [optional] 
**details** | [**MicrosoftPartnerReferralDetail**](MicrosoftPartnerReferralDetail.md) |  | [optional] 
**engagement_id** | **str** |  | [optional] 
**expiration_date_time** | **str** |  | [optional] 
**external_reference_id** | **str** |  | [optional] 
**invitations** | [**List[InvitationToPartner]**](InvitationToPartner.md) | Additional properties from Suger, used to generate connected referrals Details and Team are mandatory for non-msft invitations | [optional] 
**invite_context** | [**MicrosoftPartnerReferralInviteContext**](MicrosoftPartnerReferralInviteContext.md) |  | [optional] 
**mpn_id** | **str** |  | [optional] 
**name** | **str** |  | [optional] 
**organization_id** | **str** |  | [optional] 
**organization_name** | **str** |  | [optional] 
**qualification** | [**MicrosoftPartnerReferralQualification**](MicrosoftPartnerReferralQualification.md) |  | [optional] 
**status** | [**MicrosoftPartnerReferralStatus**](MicrosoftPartnerReferralStatus.md) |  | [optional] 
**status_reason** | **str** |  | [optional] 
**substatus** | [**MicrosoftPartnerReferralSubStatus**](MicrosoftPartnerReferralSubStatus.md) |  | [optional] 
**target** | [**List[MicrosoftPartnerReferralTarget]**](MicrosoftPartnerReferralTarget.md) |  | [optional] 
**team** | [**List[MicrosoftPartnerReferralPerson]**](MicrosoftPartnerReferralPerson.md) |  | [optional] 
**type** | [**MicrosoftPartnerReferralType**](MicrosoftPartnerReferralType.md) |  | [optional] 

## Example

```python
from suger_sdk_python.models.create_referral_request import CreateReferralRequest

# TODO update the JSON string below
json = "{}"
# create an instance of CreateReferralRequest from a JSON string
create_referral_request_instance = CreateReferralRequest.from_json(json)
# print the JSON string representation of the object
print(CreateReferralRequest.to_json())

# convert the object into a dict
create_referral_request_dict = create_referral_request_instance.to_dict()
# create an instance of CreateReferralRequest from a dict
create_referral_request_from_dict = CreateReferralRequest.from_dict(create_referral_request_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


