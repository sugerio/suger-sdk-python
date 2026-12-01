# CosellOverview


## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**active_count** | **int** |  | [optional] 
**avg_per_day** | **str** |  | [optional] 
**closed_lost_count** | **int** |  | [optional] 
**closed_won_count** | **int** |  | [optional] 
**inbound_win_rate** | **str** |  | [optional] 
**outbound_win_rate** | **str** |  | [optional] 
**tcv** | [**List[CosellTCVByCurrency]**](CosellTCVByCurrency.md) |  | [optional] 
**total_count** | **int** |  | [optional] 
**win_rate** | **str** |  | [optional] 
**win_rate_trend** | **str** |  | [optional] 
**yoy_growth_rate** | **str** |  | [optional] 

## Example

```python
from suger_sdk_python.models.cosell_overview import CosellOverview

# TODO update the JSON string below
json = "{}"
# create an instance of CosellOverview from a JSON string
cosell_overview_instance = CosellOverview.from_json(json)
# print the JSON string representation of the object
print(CosellOverview.to_json())

# convert the object into a dict
cosell_overview_dict = cosell_overview_instance.to_dict()
# create an instance of CosellOverview from a dict
cosell_overview_from_dict = CosellOverview.from_dict(cosell_overview_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


