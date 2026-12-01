# OrmCosellReferral


## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**approval_info** | [**ApprovalInfo**](ApprovalInfo.md) | ApprovalInfo holds the value of the \&quot;approval_info\&quot; field. | [optional] 
**contact_ids** | **List[str]** | ContactIds holds the value of the \&quot;contact_ids\&quot; field. | [optional] 
**creation_retry_count** | **int** | CreationRetryCount holds the value of the \&quot;creation_retry_count\&quot; field. | [optional] 
**creation_time** | **str** | CreationTime holds the value of the \&quot;creation_time\&quot; field. | [optional] 
**direction** | [**CosellreferralDirection**](CosellreferralDirection.md) | Direction holds the value of the \&quot;direction\&quot; field. | [optional] 
**dynamics365_opportunity_id** | **str** | Dynamics365OpportunityID holds the value of the \&quot;dynamics365_opportunity_id\&quot; field. | [optional] 
**error_messages** | **List[str]** | ErrorMessages holds the value of the \&quot;error_messages\&quot; field. | [optional] 
**external_creation_time** | **str** | ExternalCreationTime holds the value of the \&quot;external_creation_time\&quot; field. | [optional] 
**external_id** | **str** | ExternalID holds the value of the \&quot;external_id\&quot; field. | [optional] 
**external_last_update_time** | **str** | ExternalLastUpdateTime holds the value of the \&quot;external_last_update_time\&quot; field. | [optional] 
**hubspot_deal_id** | **str** | HubspotDealID holds the value of the \&quot;hubspot_deal_id\&quot; field. | [optional] 
**id** | **str** | ID of the ent. | [optional] 
**info** | [**ReferralInfo**](ReferralInfo.md) | Info holds the value of the \&quot;info\&quot; field. | [optional] 
**last_update_time** | **str** | LastUpdateTime holds the value of the \&quot;last_update_time\&quot; field. | [optional] 
**meta_info** | [**ReferralMetaInfo**](ReferralMetaInfo.md) | MetaInfo is deprecated. | [optional] 
**name** | **str** | Name holds the value of the \&quot;name\&quot; field. | [optional] 
**organization_id** | **str** | OrganizationID holds the value of the \&quot;organization_id\&quot; field. | [optional] 
**partner** | [**CosellreferralPartner**](CosellreferralPartner.md) | Partner holds the value of the \&quot;partner\&quot; field. | [optional] 
**partner_id** | **str** | PartnerID holds the value of the \&quot;partner_id\&quot; field. | [optional] 
**partner_status** | **str** | PartnerStatus holds the value of the \&quot;partner_status\&quot; field. | [optional] 
**salesforce_account_id** | **str** | SalesforceAccountID holds the value of the \&quot;salesforce_account_id\&quot; field. | [optional] 
**salesforce_opportunity_id** | **str** | SalesforceOpportunityID holds the value of the \&quot;salesforce_opportunity_id\&quot; field. | [optional] 
**salesforce_referral_id** | **str** | SalesforceReferralID holds the value of the \&quot;salesforce_referral_id\&quot; field. | [optional] 
**source_lead_id** | **str** | SourceLeadID holds the value of the \&quot;source_lead_id\&quot; field. | [optional] 
**stage** | **str** | Stage holds the value of the \&quot;stage\&quot; field. | [optional] 
**status** | **str** | Status holds the value of the \&quot;status\&quot; field. | [optional] 

## Example

```python
from suger_sdk_python.models.orm_cosell_referral import OrmCosellReferral

# TODO update the JSON string below
json = "{}"
# create an instance of OrmCosellReferral from a JSON string
orm_cosell_referral_instance = OrmCosellReferral.from_json(json)
# print the JSON string representation of the object
print(OrmCosellReferral.to_json())

# convert the object into a dict
orm_cosell_referral_dict = orm_cosell_referral_instance.to_dict()
# create an instance of OrmCosellReferral from a dict
orm_cosell_referral_from_dict = OrmCosellReferral.from_dict(orm_cosell_referral_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


