# OracleCceProductAttributeSelection


## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**code** | **str** |  | [optional] 
**values** | [**List[OracleCceSelectedValue]**](OracleCceSelectedValue.md) |  | [optional] 

## Example

```python
from suger_sdk_python.models.oracle_cce_product_attribute_selection import OracleCceProductAttributeSelection

# TODO update the JSON string below
json = "{}"
# create an instance of OracleCceProductAttributeSelection from a JSON string
oracle_cce_product_attribute_selection_instance = OracleCceProductAttributeSelection.from_json(json)
# print the JSON string representation of the object
print(OracleCceProductAttributeSelection.to_json())

# convert the object into a dict
oracle_cce_product_attribute_selection_dict = oracle_cce_product_attribute_selection_instance.to_dict()
# create an instance of OracleCceProductAttributeSelection from a dict
oracle_cce_product_attribute_selection_from_dict = OracleCceProductAttributeSelection.from_dict(oracle_cce_product_attribute_selection_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


