# CosellAgentReferralState


## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**approved_at** | **datetime** |  | [optional] 
**approved_by** | **str** | ApprovedBy and ApprovedAt record the person who approved the latest proposal. | [optional] 
**attempts_by_skill** | **Dict[str, int]** | AttemptsBySkill counts the agent&#39;s tries on this referral per skill: each proposal and each Auto save, rejected ones included; a NEEDS_/BLOCKED_ outcome is not a try. Kept here rather than counted from metaInfo.partnerOpsRuns, which holds only the last 10 records. At CosellAgentMaxAttempts the agent may not try again until a person resets it. | [optional] 
**aws_score_before** | **int** | AwsScoreBefore is AWS&#39;s quality score just before the agent&#39;s latest update, and AwsScoreBeforeAt when it was read, so the improvement can be shown. | [optional] 
**aws_score_before_at** | **datetime** |  | [optional] 
**cosell_motion_before** | **str** | CosellMotionBefore is AWS&#39;s co-sell motion just before the agent&#39;s latest update, for the Agent-engaged -&gt; AWS Field-engaged flip. Kept here, not read from the newest run record, which a later NEEDS_/SKIPPED_ record taken after the update would replace. | [optional] 
**fund_request** | [**CosellAgentProposal**](CosellAgentProposal.md) | FundRequest is the funding application waiting for a person to approve or reject (kind fund-request); nil when none is waiting. It is kept apart from Proposal so a fund request and a referral change can wait side by side, each decided on its own. | [optional] 
**last_cleared_by_skill** | **Dict[str, str]** | LastClearedBySkill records when a person last cleared each skill&#39;s blocker on this referral. The server refuses that skill&#39;s agent runs on the referral for CosellAgentClearHold afterwards, so the next nightly run does not raise the same blocker again. | [optional] 
**last_rejection** | [**CosellAgentRejection**](CosellAgentRejection.md) | LastRejection records the latest rejected proposal, so the agent skips the referral for a while and follows the reason. | [optional] 
**last_rejection_by_skill** | [**Dict[str, CosellAgentRejection]**](CosellAgentRejection.md) | LastRejectionBySkill records each skill&#39;s latest rejected proposal, so a skill&#39;s pick query skips the referral for a while after a person rejected that skill&#39;s proposal. LastRejection keeps only referral changes, so a rejected fund request does not hold back the enhancer. | [optional] 
**last_skipped_at** | **datetime** | LastSkippedAt is when an agent run last worked this referral and stored nothing: every value it would set already matched (no change), or the change was predicted to score lower. Neither is a try nor moves the rescore cooldown, so the skill&#39;s pick query (referral-repair.md) holds the referral for 7 days from this instead; without it a nightly run re-picks and re-researches the same referral every night. | [optional] 
**lifecycle** | [**CosellAgentLifecycle**](CosellAgentLifecycle.md) | Lifecycle is which of the five states the Proposal column shows, written with every run record so the list can filter on it: Applied and Outcome share statusCode UPDATED and differ only by whether AWS has re-scored since. Missing on referrals the agent has not worked since it was added; the console then reads statusCode. | [optional] 
**note** | **str** | Note is set only on a ProposeCosellReferralUpdate response, to say why nothing was stored (e.g. the proposal was predicted to score lower than AWS&#39;s current score). Never stored. | [optional] 
**prefill_owner** | [**SugerCosellAgentOwner**](SugerCosellAgentOwner.md) | PrefillOwner is the owner a person approved for a Pending Acceptance partner co-sell; Accept &amp; Complete opens with it. The AI service writes it. | [optional] 
**proposal** | [**CosellAgentProposal**](CosellAgentProposal.md) | Proposal is the referral change waiting for a person to approve or reject; nil when none is waiting. | [optional] 
**reason** | **str** | Reason is the specifics behind StatusCode, e.g. \&quot;No dated next step in any source\&quot;. | [optional] 
**retry_after_by_skill** | **Dict[str, str]** | RetryAfterBySkill records, per skill, a date before which that skill has nothing to do on this referral, and the skill&#39;s pick query skips the referral until then: the MPOPP funding skill&#39;s is the start of an AWS agreement that has not started yet, or a week on after one that is over. It holds back only that skill. | [optional] 
**skill_id** | **str** | SkillID is the skill that produced the latest outcome. | [optional] 
**status_code** | [**CosellAgentStatusCode**](CosellAgentStatusCode.md) | StatusCode is the outcome to show on the co-sell list and the referral. | [optional] 
**updated_at** | **datetime** | UpdatedAt is when this state last changed. | [optional] 
**worked_by_skill** | **Dict[str, str]** | WorkedBySkill records when each Partner Agent skill worked this partner co-sell, so a skill works it once and a later hand change sticks. The AI service writes it. | [optional] 

## Example

```python
from suger_sdk_python.models.cosell_agent_referral_state import CosellAgentReferralState

# TODO update the JSON string below
json = "{}"
# create an instance of CosellAgentReferralState from a JSON string
cosell_agent_referral_state_instance = CosellAgentReferralState.from_json(json)
# print the JSON string representation of the object
print(CosellAgentReferralState.to_json())

# convert the object into a dict
cosell_agent_referral_state_dict = cosell_agent_referral_state_instance.to_dict()
# create an instance of CosellAgentReferralState from a dict
cosell_agent_referral_state_from_dict = CosellAgentReferralState.from_dict(cosell_agent_referral_state_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


