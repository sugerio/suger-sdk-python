# StructsLeadInfo


## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**ace_customer_project** | [**GithubComSugerioMarketplaceServicePkgIntegrationAceTypesCustomerProjectsContext**](GithubComSugerioMarketplaceServicePkgIntegrationAceTypesCustomerProjectsContext.md) | AceCustomerProject is the CustomerProject context AWS attaches to the lead&#39;s engagement: the customer&#39;s project title, business problem and target date. Nil when AWS sent none. | [optional] 
**ace_lead_context** | [**GithubComSugerioMarketplaceServicePkgIntegrationAceTypesLeadContext**](GithubComSugerioMarketplaceServicePkgIntegrationAceTypesLeadContext.md) |  | [optional] 
**ace_lead_invitation** | [**GithubComSugerioMarketplaceServicePkgIntegrationAceTypesLeadInvitationPayload**](GithubComSugerioMarketplaceServicePkgIntegrationAceTypesLeadInvitationPayload.md) |  | [optional] 
**ace_prospect_list** | [**TypesProspectList**](TypesProspectList.md) | AceProspectList is the AWS prospect list the lead came from, with that list&#39;s readiness level. A lead on several lists keeps the one with the highest readiness level. Nil when the lead is on no prospect list. | [optional] 
**ace_prospecting_result** | [**GithubComSugerioMarketplaceServicePkgIntegrationAceTypesProspectingResult**](GithubComSugerioMarketplaceServicePkgIntegrationAceTypesProspectingResult.md) | AceProspectingResult is the AWS enrichment context (marketplace/solution scores, enriched customer profile) attached to the engagement alongside the Lead context. Populated post-accept once AWS prospecting has run. | [optional] 
**last_enrichment_time** | **str** | LastEnrichmentTime is when enrichment last reached A TERMINAL outcome — ENRICHED, NO_DATA or FAILED. Written by rds_db.UpdateCosellLeadEnrichmentState and read only by the 30-day re-enrichment gate on the manual Enrich endpoint. Nil means enrichment never finished for this lead, which is also what every row written before the field existed reads as.  Here rather than in a column because it has one writer, one reader, and is never a query predicate — the same reasoning that put AceProspectingResult here.  FAILED is included deliberately. If only the successful outcomes wrote it, a lead that keeps failing would never get a value, the gate could never engage, and every manual Enrich click would start another AWS prospecting task on an endpoint with no rate limit. | [optional] 

## Example

```python
from suger_sdk_python.models.structs_lead_info import StructsLeadInfo

# TODO update the JSON string below
json = "{}"
# create an instance of StructsLeadInfo from a JSON string
structs_lead_info_instance = StructsLeadInfo.from_json(json)
# print the JSON string representation of the object
print(StructsLeadInfo.to_json())

# convert the object into a dict
structs_lead_info_dict = structs_lead_info_instance.to_dict()
# create an instance of StructsLeadInfo from a dict
structs_lead_info_from_dict = StructsLeadInfo.from_dict(structs_lead_info_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


