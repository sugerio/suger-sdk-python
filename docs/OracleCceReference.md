# OracleCceReference


## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**id** | **str** |  | [optional] 
**system** | **str** |  | [optional] 
**type** | **str** |  | [optional] 

## Example

```python
from suger_sdk_python.models.oracle_cce_reference import OracleCceReference

# TODO update the JSON string below
json = "{}"
# create an instance of OracleCceReference from a JSON string
oracle_cce_reference_instance = OracleCceReference.from_json(json)
# print the JSON string representation of the object
print(OracleCceReference.to_json())

# convert the object into a dict
oracle_cce_reference_dict = oracle_cce_reference_instance.to_dict()
# create an instance of OracleCceReference from a dict
oracle_cce_reference_from_dict = OracleCceReference.from_dict(oracle_cce_reference_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


