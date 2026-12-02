# CommissionLifecycleEntry


## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**acted_by_org_id** | **str** | ActedByOrgID is the org the actor acted on behalf of. Empty for system. Frontend uses entry.actedByOrgId &#x3D;&#x3D;&#x3D; viewerOrgId to render \&quot;You\&quot; vs the counterparty&#39;s org name. | [optional] 
**acted_by_user_id** | **str** | ActedByUserID is the Suger user ID that took the action. Empty for system actions (initialize, auto_confirm, revert). | [optional] 
**acted_by_user_name** | **str** | ActedByUserName is the actor&#39;s display name resolved from auth at action time — a frozen snapshot, not a live lookup. UI renders the literal \&quot;Auto-confirmed\&quot; when this is empty on a system action. | [optional] 
**action** | [**StructsCommissionLifecycleAction**](StructsCommissionLifecycleAction.md) | Action that produced this transition. Identifies the actor&#39;s role: approve / mark_payment_sent / claw_back ⇒ Payer. confirm_receipt / reject_payment        ⇒ Payee. initialize / auto_confirm / revert       ⇒ system (no actor IDs). | [optional] 
**note** | **str** | Note carries per-transition metadata — free-form so future state types can carry their own metadata without a schema change.   On mark_payment_sent: REQUIRED — Payment Reference Number.   On reject_payment:    REQUIRED — rejection reason.   On claw_back:         OPTIONAL — clawback reason.   On confirm_receipt:   OPTIONAL — partner notes.   On other actions:     unused; should be empty. | [optional] 
**state** | [**StructsCommissionLifecycleState**](StructsCommissionLifecycleState.md) | State is the state AFTER this transition. The previous state is the preceding entry&#39;s State (or empty for History[0]). | [optional] 
**timestamp** | **datetime** | Timestamp is the transition time, server-stamped. Client values are ignored. | [optional] 

## Example

```python
from suger_sdk_python.models.commission_lifecycle_entry import CommissionLifecycleEntry

# TODO update the JSON string below
json = "{}"
# create an instance of CommissionLifecycleEntry from a JSON string
commission_lifecycle_entry_instance = CommissionLifecycleEntry.from_json(json)
# print the JSON string representation of the object
print(CommissionLifecycleEntry.to_json())

# convert the object into a dict
commission_lifecycle_entry_dict = commission_lifecycle_entry_instance.to_dict()
# create an instance of CommissionLifecycleEntry from a dict
commission_lifecycle_entry_from_dict = CommissionLifecycleEntry.from_dict(commission_lifecycle_entry_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


