# ReferralFundingRecommendation


## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**available_cards** | [**List[FundingCardOption]**](FundingCardOption.md) | AvailableCards lists the other funding cards this deal qualifies for, with the trigger id to request each. NOT executed: every card is its own call to the AWS agent, so they are offered rather than spent, exactly as the Console offers them for a click. | [optional] 
**aws_opportunity_id** | **str** | AWSOpportunityID is the ACE opportunity the recommendation was requested against. | [optional] 
**content** | **List[str]** | Content is the AWS agent&#39;s answer, one entry per block of prose. | [optional] 
**ctas** | [**List[AwsMcpRecommendationAction]**](AwsMcpRecommendationAction.md) | CTAs are the actions the card offers, e.g. starting a POC funding request. | [optional] 
**from_cache** | **bool** | FromCache reports whether AWS was asked again or the stored answer was reused. Answers are kept per organization, opportunity and USER for 48 hours, so another caller — a person in the Console, say — does not warm this for an agent. | [optional] 
**pending** | **bool** | Pending is true when AWS had not answered within the wait: the answer is still being generated, so call again in about a minute with the same triggerId — that call returns it, or the error if AWS failed. Content is empty. | [optional] 
**referral_id** | **str** | ReferralID is the Suger referral this was computed for. | [optional] 
**title** | **str** | Title is the heading of the deal&#39;s funding overview, as the Console shows it, whichever triggerId was run. Empty when the deal has no funding overview. | [optional] 
**trigger_id** | **str** | TriggerID is the card that produced Content — the funding overview unless one was asked for. | [optional] 

## Example

```python
from suger_sdk_python.models.referral_funding_recommendation import ReferralFundingRecommendation

# TODO update the JSON string below
json = "{}"
# create an instance of ReferralFundingRecommendation from a JSON string
referral_funding_recommendation_instance = ReferralFundingRecommendation.from_json(json)
# print the JSON string representation of the object
print(ReferralFundingRecommendation.to_json())

# convert the object into a dict
referral_funding_recommendation_dict = referral_funding_recommendation_instance.to_dict()
# create an instance of ReferralFundingRecommendation from a dict
referral_funding_recommendation_from_dict = ReferralFundingRecommendation.from_dict(referral_funding_recommendation_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


