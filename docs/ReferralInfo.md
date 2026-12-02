# ReferralInfo


## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**ace_engagement_invitation** | [**TypesEngagementInvitation**](TypesEngagementInvitation.md) | AceEngagementInvitation stores the inbound engagement invitation received from AWS Partner Central. | [optional] 
**ace_opportunity** | [**AceOpportunity**](AceOpportunity.md) | The ACE Opportunity for AWS Cosell S3 referrals. | [optional] 
**ace_opportunity_v2** | [**TypesAceOpportunityV2**](TypesAceOpportunityV2.md) | The ACE opportunity for AWS Cosell API referrals | [optional] 
**ace_outbound_engagement_invitations** | [**List[TypesEngagementInvitation]**](TypesEngagementInvitation.md) | AceOutboundEngagementInvitations stores all outbound engagement invitations sent to partners. | [optional] 
**create_microsoft_referral_request** | [**CreateReferralRequest**](CreateReferralRequest.md) |  | [optional] 
**gcp_opportunity** | [**GCPOpportunity**](GCPOpportunity.md) |  | [optional] 
**gcp_opportunity_v2** | [**TypesOpportunity**](TypesOpportunity.md) |  | [optional] 
**microsoft_referral_set** | [**MicrosoftReferralSet**](MicrosoftReferralSet.md) |  | [optional] 
**suger_opportunity** | [**SugerOpportunity**](SugerOpportunity.md) | SugerOpportunity stores the PRM co-sell opportunity data for partner&#x3D;SUGER referrals. | [optional] 

## Example

```python
from suger_sdk_python.models.referral_info import ReferralInfo

# TODO update the JSON string below
json = "{}"
# create an instance of ReferralInfo from a JSON string
referral_info_instance = ReferralInfo.from_json(json)
# print the JSON string representation of the object
print(ReferralInfo.to_json())

# convert the object into a dict
referral_info_dict = referral_info_instance.to_dict()
# create an instance of ReferralInfo from a dict
referral_info_from_dict = ReferralInfo.from_dict(referral_info_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


