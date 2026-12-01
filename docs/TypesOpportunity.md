# TypesOpportunity


## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**create_time** | **str** | Output only. CreateTime is the time when the Opportunity was created. | [optional] 
**creation_date** | [**TypesGcpCosellDate**](TypesGcpCosellDate.md) | Deprecated: Use CreateTime instead. Output only. CreationDate is the date when the Opportunity was created. | [optional] 
**creator_email** | **str** | Output only. CreatorEmail is the email of the user who created the Opportunity. | [optional] 
**customer_contacts** | [**List[TypesCustomerContact]**](TypesCustomerContact.md) | List of Customer contacts for the Opportunity, present after approval. Present only after the Opportunity is approved. Unset otherwise. Cannot be edited. Output only. | [optional] 
**customer_display_name** | **str** | Output only. CustomerDisplayName is the display name of the customer associated with the Opportunity. | [optional] 
**customer_info** | [**TypesCustomerInfo**](TypesCustomerInfo.md) | CustomerInfo holds information of the end customer. Information of the end customer used for matching to an existing customer account or for creating a new one. Required for Creating an Opportunity. Cannot be edited after the Opportunity is Approved. | [optional] 
**isv_solution_connect_info** | [**TypesIsvSolutionConnectInfo**](TypesIsvSolutionConnectInfo.md) | Optional information that can be provided for ISV deals during Create Opportunity. Cannot be edited after the Opportunity is Approved. | [optional] 
**name** | **str** | Name is the identifier for the Opportunity in the format: opportunities/{opportunity_id}. | [optional] 
**opportunity_info** | [**TypesOpportunityInfo**](TypesOpportunityInfo.md) | Required. OpportunityInfo provides details about the Opportunity during deal submission. | [optional] 
**opportunity_lines** | [**List[TypesOpportunityLine]**](TypesOpportunityLine.md) | Information about the products added to the Opportunity Present only after the Opportunity is approved. Unset otherwise. Cannot be edited. Output only. | [optional] 
**opportunity_team_members** | [**List[TypesOpportunityTeamMember]**](TypesOpportunityTeamMember.md) | Information on the Partner users with access to the Opportunity Present only after the Opportunity is approved. Unset otherwise. Cannot be edited. Output only. | [optional] 
**opportunity_type** | **str** | Optional. Indicates if the opportunity is a Regular/Independent Software Vendor/2-tier deal. If not specified, it will be treated as a Regular. Can&#39;t be edited after the Opportunity is Accepted. | [optional] 
**owner** | **str** | Output only. Owner is the name of the Google FSR (Field Sales Representative) who owns the Opportunity. | [optional] 
**owner_email** | **str** | Output only. OwnerEmail is the email of the Google FSR who owns the Opportunity. | [optional] 
**partner_info** | [**TypesPartnerInfo**](TypesPartnerInfo.md) | Optional. Opportunity information related to the sourcing Partner. Present only after the Opportunity is approved. Unset otherwise. Can be edited. | [optional] 
**qualification_info** | [**TypesQualificationInfo**](TypesQualificationInfo.md) | QualificationInfo contains information used to qualify the Opportunity for approval and incentive eligibility. Required for Creating an Opportunity. | [optional] 
**rebate_extensions** | [**List[TypesRebateExtension]**](TypesRebateExtension.md) | Information about rebate extensions requested on the Opportunity. Present only after the Opportunity is approved. Unset otherwise. Cannot be edited. Output only. | [optional] 
**sales_cycle** | [**TypesSalesCycle**](TypesSalesCycle.md) | Optional. Information related to the Sales cycle. Present only after the Opportunity is approved. Unset otherwise. Can be edited. | [optional] 
**source** | **str** | Output only. Source indicates if the Opportunity was created by Google or a Partner. | [optional] 
**stage** | [**TypesGCPOppoStage**](TypesGCPOppoStage.md) | Stage represents the sales stage of the Opportunity. New Opportunities are created in Stage 0. Can only be updated after the Opportunity is APPROVED state. Cannot be updated to CLOSED. | [optional] 
**state** | [**TypesGCPOppoState**](TypesGCPOppoState.md) | State represents the approval state of the Opportunity. Client can only set the state to DRAFT or SUBMITTED. Default: DRAFT | [optional] 
**state_description** | **str** | Output only. StateDescription contains the reason if the Opportunity was not accepted. | [optional] 
**update_time** | **str** | Output only. CreateTime is the time when the Opportunity was updated. | [optional] 
**win_loss_info** | [**TypesWinLossInfo**](TypesWinLossInfo.md) | Information about the sales cycle, present only after the Opportunity is closed. Output only | [optional] 

## Example

```python
from suger_sdk_python.models.types_opportunity import TypesOpportunity

# TODO update the JSON string below
json = "{}"
# create an instance of TypesOpportunity from a JSON string
types_opportunity_instance = TypesOpportunity.from_json(json)
# print the JSON string representation of the object
print(TypesOpportunity.to_json())

# convert the object into a dict
types_opportunity_dict = types_opportunity_instance.to_dict()
# create an instance of TypesOpportunity from a dict
types_opportunity_from_dict = TypesOpportunity.from_dict(types_opportunity_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


