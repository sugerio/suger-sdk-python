# CosellClosedWonSummary


## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**main_currency_revenue** | [**CosellRevenueMetric**](CosellRevenueMetric.md) |  | [optional] 
**other_currency_revenue** | [**List[CosellRevenueMetric]**](CosellRevenueMetric.md) |  | [optional] 
**provider_counts** | [**List[CosellProviderCount]**](CosellProviderCount.md) |  | [optional] 
**total_count** | **int** |  | [optional] 
**trend_delta** | **int** |  | [optional] 

## Example

```python
from suger_sdk_python.models.cosell_closed_won_summary import CosellClosedWonSummary

# TODO update the JSON string below
json = "{}"
# create an instance of CosellClosedWonSummary from a JSON string
cosell_closed_won_summary_instance = CosellClosedWonSummary.from_json(json)
# print the JSON string representation of the object
print(CosellClosedWonSummary.to_json())

# convert the object into a dict
cosell_closed_won_summary_dict = cosell_closed_won_summary_instance.to_dict()
# create an instance of CosellClosedWonSummary from a dict
cosell_closed_won_summary_from_dict = CosellClosedWonSummary.from_dict(cosell_closed_won_summary_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


