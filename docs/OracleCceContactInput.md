# OracleCceContactInput


## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**contact_type** | **str** |  | [optional] 
**email** | **str** |  | [optional] 
**name** | **str** |  | [optional] 
**phone** | **str** |  | [optional] 
**primary_flag** | **bool** |  | [optional] 

## Example

```python
from suger_sdk_python.models.oracle_cce_contact_input import OracleCceContactInput

# TODO update the JSON string below
json = "{}"
# create an instance of OracleCceContactInput from a JSON string
oracle_cce_contact_input_instance = OracleCceContactInput.from_json(json)
# print the JSON string representation of the object
print(OracleCceContactInput.to_json())

# convert the object into a dict
oracle_cce_contact_input_dict = oracle_cce_contact_input_instance.to_dict()
# create an instance of OracleCceContactInput from a dict
oracle_cce_contact_input_from_dict = OracleCceContactInput.from_dict(oracle_cce_contact_input_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


