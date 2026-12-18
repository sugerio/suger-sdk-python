# CosellAgentProposal


## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**blocked_fields** | **Dict[str, str]** | BlockedFields maps a field&#39;s path to why the agent left it unchanged, e.g. a close date no source names (\&quot;no date in Salesforce or calls\&quot;). | [optional] 
**changes** | **Dict[str, object]** | Changes are the ACE opportunity fields to change, shaped like the info.aceOpportunityV2 part of a merge&#x3D;true update body. referral-update only. | [optional] 
**facts** | [**List[SugerCosellAgentFact]**](SugerCosellAgentFact.md) | Facts are what a Partner Agent proposal rests on, each with its source. | [optional] 
**field_sources** | **Dict[str, str]** | FieldSources maps a changed field&#39;s path (e.g. \&quot;LifeCycle.TargetCloseDate\&quot;) to where its value came from (e.g. \&quot;Salesforce opportunity, Close Date\&quot;). Every changed date has one. | [optional] 
**fund_request** | [**CosellAgentFundRequest**](CosellAgentFundRequest.md) |  | [optional] 
**kind** | [**CosellAgentProposalKind**](CosellAgentProposalKind.md) |  | [optional] 
**line** | **str** | Line is the skill&#39;s routing line or rule a Partner Agent proposal quotes, word for word. | [optional] 
**owner** | [**SugerCosellAgentOwner**](SugerCosellAgentOwner.md) | Owner is the internal owner a Partner Agent owner-change proposal (Rep assignment) names. | [optional] 
**predicted_score** | **int** | PredictedScore is the predicted AWS quality score after the change, when checked. | [optional] 
**proposed_at** | **datetime** |  | 
**run_id** | **str** | RunID is the Partner Agent run that made the proposal. | [optional] 
**salesforce_opportunity_id** | **str** | SalesforceOpportunityID is the opportunity a Partner Agent registration proposal (AutoShare) registers. | [optional] 
**skill_id** | **str** | SkillID is the skill that made this proposal. partnerOps.skillId names the skill of the latest outcome, which a later NEEDS_ outcome from another skill replaces while this proposal waits. | [optional] 
**sources** | **List[str]** | Sources name where each fact came from (e.g. \&quot;Gong call on Sep 19\&quot;). | [optional] 

## Example

```python
from suger_sdk_python.models.cosell_agent_proposal import CosellAgentProposal

# TODO update the JSON string below
json = "{}"
# create an instance of CosellAgentProposal from a JSON string
cosell_agent_proposal_instance = CosellAgentProposal.from_json(json)
# print the JSON string representation of the object
print(CosellAgentProposal.to_json())

# convert the object into a dict
cosell_agent_proposal_dict = cosell_agent_proposal_instance.to_dict()
# create an instance of CosellAgentProposal from a dict
cosell_agent_proposal_from_dict = CosellAgentProposal.from_dict(cosell_agent_proposal_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


