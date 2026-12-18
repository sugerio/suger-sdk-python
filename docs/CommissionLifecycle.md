# CommissionLifecycle


## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**amount** | **float** | Amount is the canonical commission the Payee earns, computed ONCE at initialization (PENDING) from the Revenue Share terms + Deal Value at Won. Frozen thereafter — later edits to terms or deal value do not recompute. This is what the Partner reads on the dashboard so the showDealValue toggle never gates them out of seeing their own pay. | [optional] 
**currency** | **str** | Currency is the ISO-4217 currency for Amount. | [optional] 
**history** | [**List[CommissionLifecycleEntry]**](CommissionLifecycleEntry.md) | History is the append-only audit trail. Server-authoritative — clients never write to this field. | [optional] 
**note** | **str** | Note is REQUEST-ONLY. See top-of-block comment for the protocol. Persisted shape always has Note empty at the parent level. | [optional] 
**proposed_update** | [**CommissionUpdateProposal**](CommissionUpdateProposal.md) | ProposedUpdate is the Seller&#39;s pending post-Won terms change awaiting Payee approval. Non-nil iff State &#x3D;&#x3D; PENDING_UPDATE_APPROVAL. Set by propose_update, cleared by approve/reject/auto-approve. Server-authoritative. | [optional] 
**request_actor_org_id** | **str** |  | [optional] 
**request_actor_user_id** | **str** | RequestActorUserID / RequestActorUserName / RequestActorOrgID are request-only, like Note. The server sets them from the caller&#39;s authentication when it applies a commission action (values a client sends are ignored), records them on each new history entry (system-only revert entries excluded), and clears them before saving, so read responses never carry values for them. | [optional] 
**request_actor_user_name** | **str** |  | [optional] 
**state** | [**StructsCommissionLifecycleState**](StructsCommissionLifecycleState.md) | State is the active state. See top-of-block comment for rationale. | [optional] 

## Example

```python
from suger_sdk_python.models.commission_lifecycle import CommissionLifecycle

# TODO update the JSON string below
json = "{}"
# create an instance of CommissionLifecycle from a JSON string
commission_lifecycle_instance = CommissionLifecycle.from_json(json)
# print the JSON string representation of the object
print(CommissionLifecycle.to_json())

# convert the object into a dict
commission_lifecycle_dict = commission_lifecycle_instance.to_dict()
# create an instance of CommissionLifecycle from a dict
commission_lifecycle_from_dict = CommissionLifecycle.from_dict(commission_lifecycle_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


