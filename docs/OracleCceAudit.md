# OracleCceAudit


## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**created_by** | **str** |  | [optional] 
**creation_date** | **str** |  | [optional] 
**last_update_date** | **str** |  | [optional] 
**last_updated_by** | **str** |  | [optional] 

## Example

```python
from suger_sdk_python.models.oracle_cce_audit import OracleCceAudit

# TODO update the JSON string below
json = "{}"
# create an instance of OracleCceAudit from a JSON string
oracle_cce_audit_instance = OracleCceAudit.from_json(json)
# print the JSON string representation of the object
print(OracleCceAudit.to_json())

# convert the object into a dict
oracle_cce_audit_dict = oracle_cce_audit_instance.to_dict()
# create an instance of OracleCceAudit from a dict
oracle_cce_audit_from_dict = OracleCceAudit.from_dict(oracle_cce_audit_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


