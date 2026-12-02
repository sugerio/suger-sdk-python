# MicrosoftPartnerReferralTrackingInfo


## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**microsoft_msx_id** | **object** |  | [optional] 
**microsoft_us_fed_lead_id** | **object** |  | [optional] 
**microsoft_us_fed_opportunity_id** | **object** |  | [optional] 
**migrated_psc_deal_id** | **object** |  | [optional] 
**migrated_psc_partner_deal_id** | **object** |  | [optional] 

## Example

```python
from suger_sdk_python.models.microsoft_partner_referral_tracking_info import MicrosoftPartnerReferralTrackingInfo

# TODO update the JSON string below
json = "{}"
# create an instance of MicrosoftPartnerReferralTrackingInfo from a JSON string
microsoft_partner_referral_tracking_info_instance = MicrosoftPartnerReferralTrackingInfo.from_json(json)
# print the JSON string representation of the object
print(MicrosoftPartnerReferralTrackingInfo.to_json())

# convert the object into a dict
microsoft_partner_referral_tracking_info_dict = microsoft_partner_referral_tracking_info_instance.to_dict()
# create an instance of MicrosoftPartnerReferralTrackingInfo from a dict
microsoft_partner_referral_tracking_info_from_dict = MicrosoftPartnerReferralTrackingInfo.from_dict(microsoft_partner_referral_tracking_info_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


