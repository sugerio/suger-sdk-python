# OracleCceContact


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
from suger_sdk_python.models.oracle_cce_contact import OracleCceContact

# TODO update the JSON string below
json = "{}"
# create an instance of OracleCceContact from a JSON string
oracle_cce_contact_instance = OracleCceContact.from_json(json)
# print the JSON string representation of the object
print(OracleCceContact.to_json())

# convert the object into a dict
oracle_cce_contact_dict = oracle_cce_contact_instance.to_dict()
# create an instance of OracleCceContact from a dict
oracle_cce_contact_from_dict = OracleCceContact.from_dict(oracle_cce_contact_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


