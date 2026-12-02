# LeadEnrichmentContactSelection


## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**primary_contact_field** | **str** | PrimaryContactField is the API name of a Lookup(Contact) field on the Account that names the customer&#39;s primary contact, e.g. \&quot;Primary_Contact__c\&quot;. There is no standard field for this — Salesforce&#39;s Account object has none — so the name is whatever the organization called theirs.  A contact reached through this field is used AS-IS: the email-domain rule that every other candidate must pass is deliberately NOT applied to it. The reasoning is that an explicitly maintained field is a stronger statement about who the right person is than a domain heuristic, and the owner chose that trade-off knowingly. Do not \&quot;fix\&quot; this by adding the domain check back.  The contact must still belong to THIS Account, which is a data-integrity check rather than a policy one: a Lookup can point at any contact in the org, so a stale or automation-written value could otherwise send one customer&#39;s contact as another customer&#39;s lead.  Blank disables the whole tier. | [optional] 

## Example

```python
from suger_sdk_python.models.lead_enrichment_contact_selection import LeadEnrichmentContactSelection

# TODO update the JSON string below
json = "{}"
# create an instance of LeadEnrichmentContactSelection from a JSON string
lead_enrichment_contact_selection_instance = LeadEnrichmentContactSelection.from_json(json)
# print the JSON string representation of the object
print(LeadEnrichmentContactSelection.to_json())

# convert the object into a dict
lead_enrichment_contact_selection_dict = lead_enrichment_contact_selection_instance.to_dict()
# create an instance of LeadEnrichmentContactSelection from a dict
lead_enrichment_contact_selection_from_dict = LeadEnrichmentContactSelection.from_dict(lead_enrichment_contact_selection_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


