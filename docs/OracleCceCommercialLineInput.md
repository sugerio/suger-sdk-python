# OracleCceCommercialLineInput


## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**estimated_amount** | [**OracleCceAmount**](OracleCceAmount.md) |  | [optional] 
**product_attributes** | [**List[OracleCceProductAttributeSelection]**](OracleCceProductAttributeSelection.md) |  | [optional] 
**product_id** | **str** |  | [optional] 

## Example

```python
from suger_sdk_python.models.oracle_cce_commercial_line_input import OracleCceCommercialLineInput

# TODO update the JSON string below
json = "{}"
# create an instance of OracleCceCommercialLineInput from a JSON string
oracle_cce_commercial_line_input_instance = OracleCceCommercialLineInput.from_json(json)
# print the JSON string representation of the object
print(OracleCceCommercialLineInput.to_json())

# convert the object into a dict
oracle_cce_commercial_line_input_dict = oracle_cce_commercial_line_input_instance.to_dict()
# create an instance of OracleCceCommercialLineInput from a dict
oracle_cce_commercial_line_input_from_dict = OracleCceCommercialLineInput.from_dict(oracle_cce_commercial_line_input_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


