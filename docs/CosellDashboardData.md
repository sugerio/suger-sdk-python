# CosellDashboardData


## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**actions** | [**CosellActionsData**](CosellActionsData.md) |  | [optional] 
**closed_won** | [**CosellClosedWonSummary**](CosellClosedWonSummary.md) |  | [optional] 
**cnt_monthly** | [**List[CosellMonthlyTrend]**](CosellMonthlyTrend.md) |  | [optional] 
**overview** | [**CosellOverview**](CosellOverview.md) |  | [optional] 
**provider_metrics** | [**List[CosellProviderMetric]**](CosellProviderMetric.md) |  | [optional] 
**tcv_monthly** | [**List[CosellMonthlyTCV]**](CosellMonthlyTCV.md) |  | [optional] 
**top_contacts** | [**List[CosellTopContact]**](CosellTopContact.md) |  | [optional] 
**trends** | [**List[CosellTrendBucket]**](CosellTrendBucket.md) |  | [optional] 

## Example

```python
from suger_sdk_python.models.cosell_dashboard_data import CosellDashboardData

# TODO update the JSON string below
json = "{}"
# create an instance of CosellDashboardData from a JSON string
cosell_dashboard_data_instance = CosellDashboardData.from_json(json)
# print the JSON string representation of the object
print(CosellDashboardData.to_json())

# convert the object into a dict
cosell_dashboard_data_dict = cosell_dashboard_data_instance.to_dict()
# create an instance of CosellDashboardData from a dict
cosell_dashboard_data_from_dict = CosellDashboardData.from_dict(cosell_dashboard_data_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


