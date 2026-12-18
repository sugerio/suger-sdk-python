# OracleCceDecision


## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**confirmed_at** | **str** |  | [optional] 
**decision** | [**StructsOracleCceDecisionType**](StructsOracleCceDecisionType.md) |  | [optional] 
**last_correlation_id** | **str** |  | [optional] 
**last_error_code** | **str** |  | [optional] 
**last_error_message** | **str** |  | [optional] 
**partner_referral_id** | **str** |  | [optional] 
**reason** | **str** |  | [optional] 
**request_id** | **str** | RequestID is the ORCL-RequestId. It is persisted before the first send so a retry after a worker restart reuses it. | [optional] 
**sales_reps** | [**List[OracleCceSalesRep]**](OracleCceSalesRep.md) |  | [optional] 
**state** | [**StructsOracleCceDecisionState**](StructsOracleCceDecisionState.md) |  | [optional] 
**submitted_at** | **str** |  | [optional] 
**submitted_by** | **str** |  | [optional] 

## Example

```python
from suger_sdk_python.models.oracle_cce_decision import OracleCceDecision

# TODO update the JSON string below
json = "{}"
# create an instance of OracleCceDecision from a JSON string
oracle_cce_decision_instance = OracleCceDecision.from_json(json)
# print the JSON string representation of the object
print(OracleCceDecision.to_json())

# convert the object into a dict
oracle_cce_decision_dict = oracle_cce_decision_instance.to_dict()
# create an instance of OracleCceDecision from a dict
oracle_cce_decision_from_dict = OracleCceDecision.from_dict(oracle_cce_decision_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


