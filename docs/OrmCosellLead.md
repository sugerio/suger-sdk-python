# OrmCosellLead


## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**company_name** | **str** | CompanyName holds the value of the \&quot;company_name\&quot; field. | [optional] 
**context_id** | **str** | ContextID holds the value of the \&quot;context_id\&quot; field. | [optional] 
**converted_at** | **str** | ConvertedAt holds the value of the \&quot;converted_at\&quot; field. | [optional] 
**converted_opportunity_id** | **str** | ConvertedOpportunityID holds the value of the \&quot;converted_opportunity_id\&quot; field. | [optional] 
**converted_referral_id** | **str** | ConvertedReferralID holds the value of the \&quot;converted_referral_id\&quot; field. | [optional] 
**creation_retry_count** | **int** | CreationRetryCount holds the value of the \&quot;creation_retry_count\&quot; field. | [optional] 
**creation_time** | **str** | CreationTime holds the value of the \&quot;creation_time\&quot; field. | [optional] 
**direction** | [**CosellleadDirection**](CosellleadDirection.md) | Direction holds the value of the \&quot;direction\&quot; field. | [optional] 
**enrichment_status** | **str** | EnrichmentStatus holds the value of the \&quot;enrichment_status\&quot; field. | [optional] 
**enrichment_task_id** | **str** | EnrichmentTaskID holds the value of the \&quot;enrichment_task_id\&quot; field. | [optional] 
**error_messages** | **List[str]** | ErrorMessages holds the value of the \&quot;error_messages\&quot; field. | [optional] 
**expiration_date** | **str** | ExpirationDate holds the value of the \&quot;expiration_date\&quot; field. | [optional] 
**external_creation_time** | **str** | ExternalCreationTime holds the value of the \&quot;external_creation_time\&quot; field. | [optional] 
**external_id** | **str** | ExternalID holds the value of the \&quot;external_id\&quot; field. | [optional] 
**external_last_update_time** | **str** | ExternalLastUpdateTime holds the value of the \&quot;external_last_update_time\&quot; field. | [optional] 
**hubspot_company_id** | **str** | HubspotCompanyID holds the value of the \&quot;hubspot_company_id\&quot; field. | [optional] 
**hubspot_deal_id** | **str** | HubspotDealID holds the value of the \&quot;hubspot_deal_id\&quot; field. | [optional] 
**id** | **str** | ID of the ent. | [optional] 
**info** | [**StructsLeadInfo**](StructsLeadInfo.md) | Info holds the value of the \&quot;info\&quot; field. | [optional] 
**invitation_id** | **str** | InvitationID holds the value of the \&quot;invitation_id\&quot; field. | [optional] 
**invitation_status** | [**CosellleadInvitationStatus**](CosellleadInvitationStatus.md) | InvitationStatus holds the value of the \&quot;invitation_status\&quot; field. | [optional] 
**last_update_time** | **str** | LastUpdateTime holds the value of the \&quot;last_update_time\&quot; field. | [optional] 
**name** | **str** | Name holds the value of the \&quot;name\&quot; field. | [optional] 
**organization_id** | **str** | OrganizationID holds the value of the \&quot;organization_id\&quot; field. | [optional] 
**partner** | [**CosellleadPartner**](CosellleadPartner.md) | Partner holds the value of the \&quot;partner\&quot; field. | [optional] 
**qualification_status** | **str** | QualificationStatus holds the value of the \&quot;qualification_status\&quot; field. | [optional] 
**salesforce_account_id** | **str** | SalesforceAccountID holds the value of the \&quot;salesforce_account_id\&quot; field. | [optional] 
**salesforce_contact_id** | **str** | SalesforceContactID holds the value of the \&quot;salesforce_contact_id\&quot; field. | [optional] 
**salesforce_lead_id** | **str** | SalesforceLeadID holds the value of the \&quot;salesforce_lead_id\&quot; field. | [optional] 
**salesforce_opportunity_id** | **str** | SalesforceOpportunityID holds the value of the \&quot;salesforce_opportunity_id\&quot; field. | [optional] 
**salesforce_suger_lead_id** | **str** | SalesforceSugerLeadID holds the value of the \&quot;salesforce_suger_lead_id\&quot; field. | [optional] 
**status** | **str** | Status holds the value of the \&quot;status\&quot; field. | [optional] 

## Example

```python
from suger_sdk_python.models.orm_cosell_lead import OrmCosellLead

# TODO update the JSON string below
json = "{}"
# create an instance of OrmCosellLead from a JSON string
orm_cosell_lead_instance = OrmCosellLead.from_json(json)
# print the JSON string representation of the object
print(OrmCosellLead.to_json())

# convert the object into a dict
orm_cosell_lead_dict = orm_cosell_lead_instance.to_dict()
# create an instance of OrmCosellLead from a dict
orm_cosell_lead_from_dict = OrmCosellLead.from_dict(orm_cosell_lead_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


