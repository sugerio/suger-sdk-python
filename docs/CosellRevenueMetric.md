# CosellRevenueMetric


## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**avg_deal_size** | **float** |  | [optional] 
**currency** | **str** |  | [optional] 
**total_amount** | **float** |  | [optional] 

## Example

```python
from suger_sdk_python.models.cosell_revenue_metric import CosellRevenueMetric

# TODO update the JSON string below
json = "{}"
# create an instance of CosellRevenueMetric from a JSON string
cosell_revenue_metric_instance = CosellRevenueMetric.from_json(json)
# print the JSON string representation of the object
print(CosellRevenueMetric.to_json())

# convert the object into a dict
cosell_revenue_metric_dict = cosell_revenue_metric_instance.to_dict()
# create an instance of CosellRevenueMetric from a dict
cosell_revenue_metric_from_dict = CosellRevenueMetric.from_dict(cosell_revenue_metric_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


