# OracleCceStatus


## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**status** | **str** |  | [optional] 
**substatus** | **str** |  | [optional] 

## Example

```python
from suger_sdk_python.models.oracle_cce_status import OracleCceStatus

# TODO update the JSON string below
json = "{}"
# create an instance of OracleCceStatus from a JSON string
oracle_cce_status_instance = OracleCceStatus.from_json(json)
# print the JSON string representation of the object
print(OracleCceStatus.to_json())

# convert the object into a dict
oracle_cce_status_dict = oracle_cce_status_instance.to_dict()
# create an instance of OracleCceStatus from a dict
oracle_cce_status_from_dict = OracleCceStatus.from_dict(oracle_cce_status_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


