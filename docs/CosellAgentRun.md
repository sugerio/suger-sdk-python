# CosellAgentRun


## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**after** | [**CosellAgentRunSnapshot**](CosellAgentRunSnapshot.md) |  | [optional] 
**applied_at** | **datetime** |  | [optional] 
**applied_by** | **str** | AppliedBy is the person who approved; empty for an Auto save. | [optional] 
**attempt** | **int** | Attempt is the skill&#39;s try count on this referral once this record was made: a proposal or a save is a new try, an outcome is not. | [optional] 
**before** | [**CosellAgentRunSnapshot**](CosellAgentRunSnapshot.md) | Before is the referral as AWS saw it just before the change; After is what AWS showed after it, kept up to date with each AWS change until the agent&#39;s next attempt on the referral. | [optional] 
**cleared_by** | **str** | ClearedBy is the person who cleared the agent&#39;s blocker (CLEARED). | [optional] 
**mode** | [**StructsCosellAgentMode**](StructsCosellAgentMode.md) | Mode is the org&#39;s approval mode when the record was made: AUTO for the agent&#39;s own save, and the org&#39;s mode for a proposal or outcome (before Nov 2026 every proposal said REVIEW). | [optional] 
**proposal** | [**CosellAgentProposal**](CosellAgentProposal.md) | Proposal is the change as shown on the card, kept after it is decided. | [optional] 
**reason** | **str** | Reason is the outcome&#39;s reason, the rejection&#39;s reason, or why the record was made. | [optional] 
**recorded_at** | **datetime** |  | [optional] 
**rejected_at** | **datetime** |  | [optional] 
**rejected_by** | **str** |  | [optional] 
**reset_by** | **str** | ResetBy is the person who reset the agent&#39;s tries (ATTEMPTS_RESET). | [optional] 
**run_id** | **str** | RunID is the agent run that made this attempt (\&quot;chat\&quot; for one made in the co-sell chat). | [optional] 
**skill_id** | **str** |  | [optional] 
**status** | [**CosellAgentRunStatus**](CosellAgentRunStatus.md) |  | [optional] 

## Example

```python
from suger_sdk_python.models.cosell_agent_run import CosellAgentRun

# TODO update the JSON string below
json = "{}"
# create an instance of CosellAgentRun from a JSON string
cosell_agent_run_instance = CosellAgentRun.from_json(json)
# print the JSON string representation of the object
print(CosellAgentRun.to_json())

# convert the object into a dict
cosell_agent_run_dict = cosell_agent_run_instance.to_dict()
# create an instance of CosellAgentRun from a dict
cosell_agent_run_from_dict = CosellAgentRun.from_dict(cosell_agent_run_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


