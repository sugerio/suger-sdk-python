# OracleCceCustomer


## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**address** | [**OracleCceAddress**](OracleCceAddress.md) |  | [optional] 
**duns_number** | **str** |  | [optional] 
**name** | **str** |  | [optional] 
**website** | **str** |  | [optional] 

## Example

```python
from suger_sdk_python.models.oracle_cce_customer import OracleCceCustomer

# TODO update the JSON string below
json = "{}"
# create an instance of OracleCceCustomer from a JSON string
oracle_cce_customer_instance = OracleCceCustomer.from_json(json)
# print the JSON string representation of the object
print(OracleCceCustomer.to_json())

# convert the object into a dict
oracle_cce_customer_dict = oracle_cce_customer_instance.to_dict()
# create an instance of OracleCceCustomer from a dict
oracle_cce_customer_from_dict = OracleCceCustomer.from_dict(oracle_cce_customer_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


