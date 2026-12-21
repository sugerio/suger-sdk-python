# IdentityConctactInfo


## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**company_location** | **str** |  | [optional] 
**company_name** | **str** |  | [optional] 
**cosell_partner_metrics** | [**CosellPartnerContactMetrics**](CosellPartnerContactMetrics.md) | CosellPartnerMetrics holds computed metrics for partner contacts (AWS PDMs, Azure PMs, GCP contacts). Only populated for contacts with tags containing \&quot;partner\&quot;. | [optional] 
**country** | **str** | Country is the contact&#39;s direct country. AWS checkout supplies an ISO alpha-3 code. | [optional] 
**enriched_contact_info** | [**CompanyContact**](CompanyContact.md) | Enriched contact information from enrichment service | [optional] 
**last_modified_by** | **str** |  | [optional] 
**partner** | [**Partner**](Partner.md) |  | [optional] 
**phone_number** | **str** |  | [optional] 
**role** | **str** |  | [optional] 
**salesforce_account_ids** | **List[str]** | SalesforceAccountIDs and SalesforceOpportunityIDs are the Salesforce Accounts and Opportunities this contact was added to from that record&#39;s contact panel, which then lists them. Each CRM&#39;s records go under keys of their own. | [optional] 
**salesforce_opportunity_ids** | **List[str]** |  | [optional] 
**sources** | **List[str]** | Sources records how Suger learned of this contact (ContactSource* values). It is an append-only set: writers add a value only when absent through AddContactSource, a targeted jsonb_set on this key, and never replace or remove values. Unrelated to CosellPartnerMetrics.Source, which is a co-sell field. | [optional] 

## Example

```python
from suger_sdk_python.models.identity_conctact_info import IdentityConctactInfo

# TODO update the JSON string below
json = "{}"
# create an instance of IdentityConctactInfo from a JSON string
identity_conctact_info_instance = IdentityConctactInfo.from_json(json)
# print the JSON string representation of the object
print(IdentityConctactInfo.to_json())

# convert the object into a dict
identity_conctact_info_dict = identity_conctact_info_instance.to_dict()
# create an instance of IdentityConctactInfo from a dict
identity_conctact_info_from_dict = IdentityConctactInfo.from_dict(identity_conctact_info_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


