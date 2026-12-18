# OracleCceAmount


## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**currency_code** | **str** |  | [optional] 
**value** | **str** |  | [optional] 

## Example

```python
from suger_sdk_python.models.oracle_cce_amount import OracleCceAmount

# TODO update the JSON string below
json = "{}"
# create an instance of OracleCceAmount from a JSON string
oracle_cce_amount_instance = OracleCceAmount.from_json(json)
# print the JSON string representation of the object
print(OracleCceAmount.to_json())

# convert the object into a dict
oracle_cce_amount_dict = oracle_cce_amount_instance.to_dict()
# create an instance of OracleCceAmount from a dict
oracle_cce_amount_from_dict = OracleCceAmount.from_dict(oracle_cce_amount_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


