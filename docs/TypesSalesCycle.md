# TypesSalesCycle


## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**close_date** | [**TypesGcpCosellDate**](TypesGcpCosellDate.md) | The date when the Opportunity is closed. | [optional] 
**close_date_push_count** | **int** | The number of times the close date has been pushed/changed. | [optional] 
**partner_ready_to_close** | **str** | Partner&#39;s readiness to close stage. This can be edited after the Opportunity is approved. | [optional] 
**prm_site_details** | **str** | PRM site details associated with the Opportunity. | [optional] 

## Example

```python
from suger_sdk_python.models.types_sales_cycle import TypesSalesCycle

# TODO update the JSON string below
json = "{}"
# create an instance of TypesSalesCycle from a JSON string
types_sales_cycle_instance = TypesSalesCycle.from_json(json)
# print the JSON string representation of the object
print(TypesSalesCycle.to_json())

# convert the object into a dict
types_sales_cycle_dict = types_sales_cycle_instance.to_dict()
# create an instance of TypesSalesCycle from a dict
types_sales_cycle_from_dict = TypesSalesCycle.from_dict(types_sales_cycle_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


