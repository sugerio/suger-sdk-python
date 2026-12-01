# SugerCoSellPartnerInput


## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**attribution_role** | [**StructsSugerAttributionRole**](StructsSugerAttributionRole.md) | AttributionRole is this partner&#39;s role on the deal: \&quot;sourced\&quot; / \&quot;influenced\&quot; / \&quot;transacted\&quot; or a custom non-empty string. | [optional] 
**next_steps** | **str** | NextSteps is the immediate next actions for THIS partner. Omit it and this partner&#39;s copy is created with no next steps. | [optional] 
**notes_for_partner** | **str** | NotesForPartner is free-form collaboration notes for THIS partner. Omit it and this partner&#39;s copy is created with no notes; notes written for one partner are never copied onto another&#39;s. | [optional] 
**partner_needs** | **List[str]** | PartnerNeeds is what the originating party needs from THIS partner (\&quot;What I need from partner\&quot;), captured per-partner. Omit it and this partner&#39;s copy is created with no needs — the value is never inherited from another partner&#39;s copy or from a deal-level default. | [optional] 
**partner_team** | [**List[SugerTeamMember]**](SugerTeamMember.md) | PartnerTeam is the people at THIS partner on the co-sell, in order: PartnerTeam[0] receives it. They are seated as the partner copy&#39;s Team and added to the sender&#39;s contacts when the co-sell is accepted. Each is in the sender&#39;s contacts for the partner, is the partnership&#39;s partner champion, or is a valid company address outside the sender&#39;s own domain. With recipientMode CONTACT and no PartnerTeam, the partnership&#39;s partner champion receives it. | [optional] 
**partnership_id** | **str** | PartnershipID is the PRM partnership id for this partner. Must be a seller-side partnership owned by the caller&#39;s org. | [optional] 
**recipient_mode** | [**SugerPartnerRecipientMode**](SugerPartnerRecipientMode.md) |  | [optional] 
**revenue_share_terms** | [**SugerRevenueShareTerms**](SugerRevenueShareTerms.md) | RevenueShareTerms are this partner&#39;s own commission terms. | [optional] 
**show_deal_value_to_partner** | **bool** | ShowDealValueToPartner controls deal-value visibility on this partner&#39;s copy. nil defaults to visible. | [optional] 

## Example

```python
from suger_sdk_python.models.suger_co_sell_partner_input import SugerCoSellPartnerInput

# TODO update the JSON string below
json = "{}"
# create an instance of SugerCoSellPartnerInput from a JSON string
suger_co_sell_partner_input_instance = SugerCoSellPartnerInput.from_json(json)
# print the JSON string representation of the object
print(SugerCoSellPartnerInput.to_json())

# convert the object into a dict
suger_co_sell_partner_input_dict = suger_co_sell_partner_input_instance.to_dict()
# create an instance of SugerCoSellPartnerInput from a dict
suger_co_sell_partner_input_from_dict = SugerCoSellPartnerInput.from_dict(suger_co_sell_partner_input_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


