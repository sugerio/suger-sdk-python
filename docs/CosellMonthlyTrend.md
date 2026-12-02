# CosellMonthlyTrend


## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**inbound_count** | **int** |  | [optional] 
**month** | **str** |  | [optional] 
**outbound_count** | **int** |  | [optional] 
**total** | **int** |  | [optional] 

## Example

```python
from suger_sdk_python.models.cosell_monthly_trend import CosellMonthlyTrend

# TODO update the JSON string below
json = "{}"
# create an instance of CosellMonthlyTrend from a JSON string
cosell_monthly_trend_instance = CosellMonthlyTrend.from_json(json)
# print the JSON string representation of the object
print(CosellMonthlyTrend.to_json())

# convert the object into a dict
cosell_monthly_trend_dict = cosell_monthly_trend_instance.to_dict()
# create an instance of CosellMonthlyTrend from a dict
cosell_monthly_trend_from_dict = CosellMonthlyTrend.from_dict(cosell_monthly_trend_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


