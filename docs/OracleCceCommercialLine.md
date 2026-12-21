# OracleCceCommercialLine


## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**audit** | [**OracleCceAudit**](OracleCceAudit.md) |  | [optional] 
**commercial_line_id** | **str** |  | [optional] 
**estimated_amount** | [**OracleCceAmount**](OracleCceAmount.md) |  | [optional] 
**product_attributes** | [**List[OracleCceProductAttribute]**](OracleCceProductAttribute.md) | ProductAttributes are coded attributes of the line, such as MODEL_PREFERENCE (Model Preference: Codex, GPT). Oracle may add other codes; they are kept and shown as sent. | [optional] 
**product_id** | **str** |  | [optional] 
**product_name** | **str** |  | [optional] 

## Example

```python
from suger_sdk_python.models.oracle_cce_commercial_line import OracleCceCommercialLine

# TODO update the JSON string below
json = "{}"
# create an instance of OracleCceCommercialLine from a JSON string
oracle_cce_commercial_line_instance = OracleCceCommercialLine.from_json(json)
# print the JSON string representation of the object
print(OracleCceCommercialLine.to_json())

# convert the object into a dict
oracle_cce_commercial_line_dict = oracle_cce_commercial_line_instance.to_dict()
# create an instance of OracleCceCommercialLine from a dict
oracle_cce_commercial_line_from_dict = OracleCceCommercialLine.from_dict(oracle_cce_commercial_line_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


