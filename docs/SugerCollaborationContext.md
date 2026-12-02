# SugerCollaborationContext


## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**deal_role** | [**StructsSugerDealRole**](StructsSugerDealRole.md) | DealRole here is the COUNTERPARTY&#39;s role on this copy — the inverse of SugerOpportunity.DealRole on the same row. Stored so each copy carries its own self-contained view of the engagement; not the source of truth for \&quot;my role\&quot; (that lives on the outer SugerOpportunity.DealRole). | [optional] 
**invited_by** | [**SugerInvitedByInfo**](SugerInvitedByInfo.md) | InvitedBy is the originating party that invited the partner. | [optional] 
**notes** | **str** | Notes are free-form notes from the originating party to the partner. | [optional] 
**partner_needs** | **List[str]** | PartnerNeeds enumerates what the originating party needs from the partner. | [optional] 

## Example

```python
from suger_sdk_python.models.suger_collaboration_context import SugerCollaborationContext

# TODO update the JSON string below
json = "{}"
# create an instance of SugerCollaborationContext from a JSON string
suger_collaboration_context_instance = SugerCollaborationContext.from_json(json)
# print the JSON string representation of the object
print(SugerCollaborationContext.to_json())

# convert the object into a dict
suger_collaboration_context_dict = suger_collaboration_context_instance.to_dict()
# create an instance of SugerCollaborationContext from a dict
suger_collaboration_context_from_dict = SugerCollaborationContext.from_dict(suger_collaboration_context_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


