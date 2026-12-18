# OracleCceCommercialLinesWrite


## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**confirmed_at** | **str** |  | [optional] 
**last_correlation_id** | **str** |  | [optional] 
**last_error_code** | **str** |  | [optional] 
**last_error_message** | **str** |  | [optional] 
**lines** | [**List[OracleCceCommercialLineInput]**](OracleCceCommercialLineInput.md) |  | [optional] 
**request_id** | **str** | RequestID is the base of the ORCL-RequestId of each line write, persisted before the first send: a resend of the same write reuses its ID, so Oracle applies it once. | [optional] 
**state** | [**StructsOracleCceDecisionState**](StructsOracleCceDecisionState.md) |  | [optional] 
**submitted_at** | **str** |  | [optional] 

## Example

```python
from suger_sdk_python.models.oracle_cce_commercial_lines_write import OracleCceCommercialLinesWrite

# TODO update the JSON string below
json = "{}"
# create an instance of OracleCceCommercialLinesWrite from a JSON string
oracle_cce_commercial_lines_write_instance = OracleCceCommercialLinesWrite.from_json(json)
# print the JSON string representation of the object
print(OracleCceCommercialLinesWrite.to_json())

# convert the object into a dict
oracle_cce_commercial_lines_write_dict = oracle_cce_commercial_lines_write_instance.to_dict()
# create an instance of OracleCceCommercialLinesWrite from a dict
oracle_cce_commercial_lines_write_from_dict = OracleCceCommercialLinesWrite.from_dict(oracle_cce_commercial_lines_write_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


