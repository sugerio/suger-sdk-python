# OracleCceProductAttribute


## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**code** | **str** |  | [optional] 
**display_name** | **str** |  | [optional] 
**values** | [**List[OracleCceProductAttributeValue]**](OracleCceProductAttributeValue.md) |  | [optional] 

## Example

```python
from suger_sdk_python.models.oracle_cce_product_attribute import OracleCceProductAttribute

# TODO update the JSON string below
json = "{}"
# create an instance of OracleCceProductAttribute from a JSON string
oracle_cce_product_attribute_instance = OracleCceProductAttribute.from_json(json)
# print the JSON string representation of the object
print(OracleCceProductAttribute.to_json())

# convert the object into a dict
oracle_cce_product_attribute_dict = oracle_cce_product_attribute_instance.to_dict()
# create an instance of OracleCceProductAttribute from a dict
oracle_cce_product_attribute_from_dict = OracleCceProductAttribute.from_dict(oracle_cce_product_attribute_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


