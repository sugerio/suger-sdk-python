# ProposeCosellReferralUpdateRequest


## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**auto_submit** | **bool** | AutoSubmit files a fund-request right away instead of waiting for a person. Set only by Suger&#39;s own Co-sell Agent in Auto mode; ignored without runId. | [optional] 
**blocked_fields** | **Dict[str, str]** | BlockedFields maps a field&#39;s path to why it was left unchanged, e.g. {\&quot;LifeCycle.TargetCloseDate\&quot;: \&quot;no close date in the Salesforce opportunity or the calls\&quot;}. UPDATE_PROPOSED only. | [optional] 
**changes** | [**TypesAceOpportunityV2**](TypesAceOpportunityV2.md) |  | [optional] 
**field_sources** | **Dict[str, str]** | FieldSources maps a changed field&#39;s path (e.g. \&quot;LifeCycle.TargetCloseDate\&quot;) to where its value came from, as a seller would recognise it (e.g. \&quot;Salesforce opportunity, Close Date\&quot;). Required for every date the proposal changes (LifeCycle.TargetCloseDate, SoftwareRevenue.EffectiveDate, SoftwareRevenue.ExpirationDate): a date no source names exactly is left unchanged and listed in BlockedFields instead. UPDATE_PROPOSED only. | [optional] 
**fund_request** | [**CosellAgentFundRequest**](CosellAgentFundRequest.md) |  | [optional] 
**kind** | [**CosellAgentProposalKind**](CosellAgentProposalKind.md) |  | [optional] 
**predicted_score** | **int** | PredictedScore is the predicted AWS quality score after the change, when checked. | [optional] 
**reason** | **str** | Reason is the specifics, shown next to the outcome. Required unless StatusCode is UPDATE_PROPOSED. | [optional] 
**run_by** | **str** | RunBy names the person the agent run acts for (who started it, or who turned nightly runs on). Set by Suger&#39;s own Co-sell Agent; recorded as the approver of an AutoSubmit fund-request. | [optional] 
**run_id** | **str** | RunID names the agent run that made the proposal. Set by Suger&#39;s own agent; a proposal made in the co-sell chat has none and is recorded as \&quot;chat\&quot;. | [optional] 
**skill_id** | **str** | SkillID is the skill that made the proposal. | 
**sources** | **List[str]** | Sources name where each fact came from. | [optional] 
**status_code** | [**CosellAgentStatusCode**](CosellAgentStatusCode.md) | StatusCode is UPDATE_PROPOSED for a change, or the outcome when there is nothing to change (NEEDS_NEXT_STEP, NEEDS_CONTACT, NEEDS_ADDRESS, NEEDS_OTHER, DUPLICATE_FOUND, BLOCKED_SENSITIVE, BLOCKED_PAYLOAD). | 

## Example

```python
from suger_sdk_python.models.propose_cosell_referral_update_request import ProposeCosellReferralUpdateRequest

# TODO update the JSON string below
json = "{}"
# create an instance of ProposeCosellReferralUpdateRequest from a JSON string
propose_cosell_referral_update_request_instance = ProposeCosellReferralUpdateRequest.from_json(json)
# print the JSON string representation of the object
print(ProposeCosellReferralUpdateRequest.to_json())

# convert the object into a dict
propose_cosell_referral_update_request_dict = propose_cosell_referral_update_request_instance.to_dict()
# create an instance of ProposeCosellReferralUpdateRequest from a dict
propose_cosell_referral_update_request_from_dict = ProposeCosellReferralUpdateRequest.from_dict(propose_cosell_referral_update_request_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


