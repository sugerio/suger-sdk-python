# LeadEnrichmentFieldMapping


## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**business_problem** | [**EnrichmentInputSource**](EnrichmentInputSource.md) |  | [optional] 
**business_title** | [**EnrichmentInputSource**](EnrichmentInputSource.md) | BusinessTitle is AWS-required, not optional.  MEASURED, not assumed (2026-09-10, Sandbox catalog, vendored partnercentralselling v1.21.1): CreateEngagement with a Lead context omitting Contact.BusinessTitle is rejected as a missing required field, and so are Interactions, Interactions[].Contact, FirstName, LastName and Email. These are AWS&#39;s own Smithy @required traits — the SDK validator refuses the call before a request is sent, so this is not catalog-dependent.  The design document and the reference mockup both mark Business Title OPTIONAL. They are wrong; do not \&quot;fix\&quot; this back to match them. Making it optional would let a mapping pass save-time validation and then fail at AWS, which is the exact failure the required flag prevents. | [optional] 
**city** | [**EnrichmentInputSource**](EnrichmentInputSource.md) | --- optional --- | [optional] 
**company_name** | [**EnrichmentInputSource**](EnrichmentInputSource.md) | --- required by Suger before any AWS call --- | [optional] 
**country_code** | [**EnrichmentInputSource**](EnrichmentInputSource.md) |  | [optional] 
**email** | [**EnrichmentInputSource**](EnrichmentInputSource.md) |  | [optional] 
**first_name** | [**EnrichmentInputSource**](EnrichmentInputSource.md) |  | [optional] 
**industry** | [**EnrichmentInputSource**](EnrichmentInputSource.md) |  | [optional] 
**last_name** | [**EnrichmentInputSource**](EnrichmentInputSource.md) |  | [optional] 
**phone** | [**EnrichmentInputSource**](EnrichmentInputSource.md) |  | [optional] 
**postal_code** | [**EnrichmentInputSource**](EnrichmentInputSource.md) |  | [optional] 
**state_or_region** | [**EnrichmentInputSource**](EnrichmentInputSource.md) | StateOrRegion is AWS-required when the country is US. Enforceable at save time only when the country is a CONSTANT; when it comes from a field the per-record value is unknown until submission, and the per-record MISSING_STATE_FOR_US rejection owns that case. | [optional] 
**use_case** | [**EnrichmentInputSource**](EnrichmentInputSource.md) |  | [optional] 
**website_url** | [**EnrichmentInputSource**](EnrichmentInputSource.md) | WebsiteURL is required by SUGER, not by AWS. Measured the same way as BusinessTitle below: AWS accepts a lead with no WebsiteUrl. Suger needs it because the Account website supplies the domain the derived contact&#39;s email is matched against, which is the guard that keeps the transmitted person an employee of the target company. Operator-facing copy must say so — telling someone \&quot;AWS requires a website\&quot; sends them to AWS with a question AWS will contradict. | [optional] 

## Example

```python
from suger_sdk_python.models.lead_enrichment_field_mapping import LeadEnrichmentFieldMapping

# TODO update the JSON string below
json = "{}"
# create an instance of LeadEnrichmentFieldMapping from a JSON string
lead_enrichment_field_mapping_instance = LeadEnrichmentFieldMapping.from_json(json)
# print the JSON string representation of the object
print(LeadEnrichmentFieldMapping.to_json())

# convert the object into a dict
lead_enrichment_field_mapping_dict = lead_enrichment_field_mapping_instance.to_dict()
# create an instance of LeadEnrichmentFieldMapping from a dict
lead_enrichment_field_mapping_from_dict = LeadEnrichmentFieldMapping.from_dict(lead_enrichment_field_mapping_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


