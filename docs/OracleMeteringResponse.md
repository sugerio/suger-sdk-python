# OracleMeteringResponse


## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**error** | **str** |  | [optional] 
**opc_request_id** | **str** |  | [optional] 

## Example

```python
from suger_sdk_python.models.oracle_metering_response import OracleMeteringResponse

# TODO update the JSON string below
json = "{}"
# create an instance of OracleMeteringResponse from a JSON string
oracle_metering_response_instance = OracleMeteringResponse.from_json(json)
# print the JSON string representation of the object
print(OracleMeteringResponse.to_json())

# convert the object into a dict
oracle_metering_response_dict = oracle_metering_response_instance.to_dict()
# create an instance of OracleMeteringResponse from a dict
oracle_metering_response_from_dict = OracleMeteringResponse.from_dict(oracle_metering_response_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


