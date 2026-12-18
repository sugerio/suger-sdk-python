# OracleCceOutcome


## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**confirmed_at** | **str** |  | [optional] 
**last_correlation_id** | **str** |  | [optional] 
**last_error_code** | **str** |  | [optional] 
**last_error_message** | **str** |  | [optional] 
**notes** | **str** |  | [optional] 
**outcome** | [**StructsOracleCceOutcomeType**](StructsOracleCceOutcomeType.md) |  | [optional] 
**request_id** | **str** | RequestID is the ORCL-RequestId, persisted before the first send and reused on retries. | [optional] 
**source_opportunity_id** | **str** | SourceOpportunityID is the CRM opportunity whose close produced the outcome. | [optional] 
**source_stage** | **str** |  | [optional] 
**state** | [**StructsOracleCceDecisionState**](StructsOracleCceDecisionState.md) |  | [optional] 
**submitted_at** | **str** |  | [optional] 
**submitted_by** | **str** | SubmittedBy is who chose the outcome by hand (Won / Lost in the Console or Salesforce); empty when the CRM -&gt; ORACLE field mapping produced it. | [optional] 

## Example

```python
from suger_sdk_python.models.oracle_cce_outcome import OracleCceOutcome

# TODO update the JSON string below
json = "{}"
# create an instance of OracleCceOutcome from a JSON string
oracle_cce_outcome_instance = OracleCceOutcome.from_json(json)
# print the JSON string representation of the object
print(OracleCceOutcome.to_json())

# convert the object into a dict
oracle_cce_outcome_dict = oracle_cce_outcome_instance.to_dict()
# create an instance of OracleCceOutcome from a dict
oracle_cce_outcome_from_dict = OracleCceOutcome.from_dict(oracle_cce_outcome_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


