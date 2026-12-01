# LeadEnrichmentAutoShare


## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**conditions** | **str** | Conditions is a SOQL WHERE-clause body, in the same string form the existing co-sell auto-share query builder already consumes. It is operator-authored input that reaches a query against the customer&#39;s own Salesforce, so it MUST pass salesforce.ValidateSyncFilterCondition before any SOQL is built — on save, on preview, and on the scheduled run alike. pkg/structs cannot call that validator itself (pkg/integration/salesforce imports this package), so the handler does. | [optional] 
**enabled** | **bool** | Enabled gates the scheduled run and DEFAULTS TO FALSE. Configuring or validating a condition must never be the thing that starts creating leads; turning this on is. It is per config, so the Lead and Contact populations enable independently, and it gates only the automatic path. | [optional] 

## Example

```python
from suger_sdk_python.models.lead_enrichment_auto_share import LeadEnrichmentAutoShare

# TODO update the JSON string below
json = "{}"
# create an instance of LeadEnrichmentAutoShare from a JSON string
lead_enrichment_auto_share_instance = LeadEnrichmentAutoShare.from_json(json)
# print the JSON string representation of the object
print(LeadEnrichmentAutoShare.to_json())

# convert the object into a dict
lead_enrichment_auto_share_dict = lead_enrichment_auto_share_instance.to_dict()
# create an instance of LeadEnrichmentAutoShare from a dict
lead_enrichment_auto_share_from_dict = LeadEnrichmentAutoShare.from_dict(lead_enrichment_auto_share_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


