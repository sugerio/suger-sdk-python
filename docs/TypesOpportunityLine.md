# TypesOpportunityLine


## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**description** | **str** |  | [optional] 
**display_name** | **str** |  | [optional] 
**list_price** | [**TypesGCPMoney**](TypesGCPMoney.md) |  | [optional] 
**metric** | **str** |  | [optional] 
**quantity** | **int** |  | [optional] 
**sales_price** | [**TypesGCPMoney**](TypesGCPMoney.md) |  | [optional] 
**total_price** | [**TypesGCPMoney**](TypesGCPMoney.md) |  | [optional] 

## Example

```python
from suger_sdk_python.models.types_opportunity_line import TypesOpportunityLine

# TODO update the JSON string below
json = "{}"
# create an instance of TypesOpportunityLine from a JSON string
types_opportunity_line_instance = TypesOpportunityLine.from_json(json)
# print the JSON string representation of the object
print(TypesOpportunityLine.to_json())

# convert the object into a dict
types_opportunity_line_dict = types_opportunity_line_instance.to_dict()
# create an instance of TypesOpportunityLine from a dict
types_opportunity_line_from_dict = TypesOpportunityLine.from_dict(types_opportunity_line_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


