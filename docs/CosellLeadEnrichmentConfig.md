# CosellLeadEnrichmentConfig


## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**auto_share** | [**LeadEnrichmentAutoShare**](LeadEnrichmentAutoShare.md) |  | [optional] 
**contact_selection** | [**LeadEnrichmentContactSelection**](LeadEnrichmentContactSelection.md) | ContactSelection is optional; the zero value is the default selection rule. | [optional] 
**crm_partner** | [**Partner**](Partner.md) | CrmPartner is SALESFORCE or HUBSPOT (CS-UNK-257). Reuses the wide Partner enum but is named to communicate that only the CRM subset is valid; Validate rejects anything else rather than silently accepting it. | [optional] 
**field_mapping** | [**LeadEnrichmentFieldMapping**](LeadEnrichmentFieldMapping.md) |  | [optional] 
**industry_value_map** | **Dict[str, str]** | IndustryValueMap translates a CRM industry picklist value to one of AWS&#39;s closed industry values. Required because AWS enforces an enum and customer picklists are arbitrary. The AWS side is validated against the installed SDK&#39;s Industry enum, never a hand-copied literal, so it cannot drift from what AWS accepts. | [optional] 
**last_validated_at** | **datetime** | LastValidatedAt is informational, mirroring CosellAccountMappingConfig. The read path does not consult it. | [optional] 
**source_object** | **str** | SourceObject is DEPRECATED and quarantine-only. Nothing writes it and no valid config carries it; it exists so a configuration saved under the superseded Lead/Contact model can be RECOGNISED and held back rather than silently reinterpreted as an Account mapping.  Deleting the field outright is what would be unsafe. Industry, Phone and Website are standard fields on BOTH the Salesforce Lead and the Account, so a superseded LEAD mapping would deserialize into something that looks valid, map the wrong columns, and — if its autoShare.enabled was already true — start submitting on the next cron tick with no error shown anywhere.  The save path force-clears it, so a client cannot quarantine its own organization by sending one. | [optional] 

## Example

```python
from suger_sdk_python.models.cosell_lead_enrichment_config import CosellLeadEnrichmentConfig

# TODO update the JSON string below
json = "{}"
# create an instance of CosellLeadEnrichmentConfig from a JSON string
cosell_lead_enrichment_config_instance = CosellLeadEnrichmentConfig.from_json(json)
# print the JSON string representation of the object
print(CosellLeadEnrichmentConfig.to_json())

# convert the object into a dict
cosell_lead_enrichment_config_dict = cosell_lead_enrichment_config_instance.to_dict()
# create an instance of CosellLeadEnrichmentConfig from a dict
cosell_lead_enrichment_config_from_dict = CosellLeadEnrichmentConfig.from_dict(cosell_lead_enrichment_config_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


