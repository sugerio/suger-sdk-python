# OracleMeteringRequest


## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**compartment_id** | **str** |  | [optional] 
**idempotency_token** | **str** |  | [optional] 
**records** | [**List[OracleUsageRecordSubmission]**](OracleUsageRecordSubmission.md) |  | [optional] 

## Example

```python
from suger_sdk_python.models.oracle_metering_request import OracleMeteringRequest

# TODO update the JSON string below
json = "{}"
# create an instance of OracleMeteringRequest from a JSON string
oracle_metering_request_instance = OracleMeteringRequest.from_json(json)
# print the JSON string representation of the object
print(OracleMeteringRequest.to_json())

# convert the object into a dict
oracle_metering_request_dict = oracle_metering_request_instance.to_dict()
# create an instance of OracleMeteringRequest from a dict
oracle_metering_request_from_dict = OracleMeteringRequest.from_dict(oracle_metering_request_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


