# CommissionUpdateProposal


## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**auto_approval_deadline** | **datetime** | AutoApprovalDeadline is when the proposal auto-approves if neither party acts: clawback expiry when a clawback window is set, else SubmittedAt + 30d. Computed at propose time; enforced by the auto-approval cron. | [optional] 
**prior_state** | [**StructsCommissionLifecycleState**](StructsCommissionLifecycleState.md) | PriorState is the state the lifecycle was in when the proposal was made and the state it reverts to on approve/reject/auto-approve. Always PENDING or APPROVED. Carried forward unchanged when a proposal supersedes another. | [optional] 
**proposal_id** | **str** | ProposalID is a server-generated UUID, stable across a supersession chain&#39;s history entries so the audit trail can reference which proposal an entry belongs to. | [optional] 
**proposed_terms** | [**SugerRevenueShareTerms**](SugerRevenueShareTerms.md) | ProposedTerms is the full requested terms object. Required. | [optional] 
**reason** | **str** | Reason is the Seller&#39;s required justification (1-500 chars). | [optional] 
**submitted_at** | **datetime** |  | [optional] 
**submitted_by_org_id** | **str** |  | [optional] 
**submitted_by_user_id** | **str** | SubmittedBy* capture the proposing Seller user + org, server-stamped from auth (never client-supplied), snapshotted at propose time. | [optional] 
**submitted_by_user_name** | **str** |  | [optional] 

## Example

```python
from suger_sdk_python.models.commission_update_proposal import CommissionUpdateProposal

# TODO update the JSON string below
json = "{}"
# create an instance of CommissionUpdateProposal from a JSON string
commission_update_proposal_instance = CommissionUpdateProposal.from_json(json)
# print the JSON string representation of the object
print(CommissionUpdateProposal.to_json())

# convert the object into a dict
commission_update_proposal_dict = commission_update_proposal_instance.to_dict()
# create an instance of CommissionUpdateProposal from a dict
commission_update_proposal_from_dict = CommissionUpdateProposal.from_dict(commission_update_proposal_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


