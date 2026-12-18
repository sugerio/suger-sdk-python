# OracleCceCreate


## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**confirmed_at** | **str** |  | [optional] 
**engagement_id** | **str** | EngagementID is the engagement Oracle created, set once confirmed. | [optional] 
**last_correlation_id** | **str** |  | [optional] 
**last_error_code** | **str** |  | [optional] 
**last_error_message** | **str** |  | [optional] 
**request** | [**OracleCceCreateEngagementRequest**](OracleCceCreateEngagementRequest.md) |  | [optional] 
**request_id** | **str** | RequestID is the ORCL-RequestId, persisted before the first send and reused on resends. | [optional] 
**result_unknown** | **bool** | ResultUnknown is true on a FAILED create Oracle never answered (it may have created the engagement). Submitting the same request again reuses RequestID, so Oracle answers with what it did instead of refusing a second engagement for the referral. | [optional] 
**state** | [**StructsOracleCceDecisionState**](StructsOracleCceDecisionState.md) |  | [optional] 
**submitted_at** | **str** |  | [optional] 
**submitted_by** | **str** |  | [optional] 

## Example

```python
from suger_sdk_python.models.oracle_cce_create import OracleCceCreate

# TODO update the JSON string below
json = "{}"
# create an instance of OracleCceCreate from a JSON string
oracle_cce_create_instance = OracleCceCreate.from_json(json)
# print the JSON string representation of the object
print(OracleCceCreate.to_json())

# convert the object into a dict
oracle_cce_create_dict = oracle_cce_create_instance.to_dict()
# create an instance of OracleCceCreate from a dict
oracle_cce_create_from_dict = OracleCceCreate.from_dict(oracle_cce_create_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


