# RevenueReportSeriesPoint


## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**amount** | **float** |  | [optional] 
**var_date** | **datetime** |  | [optional] 

## Example

```python
from suger_sdk_python.models.revenue_report_series_point import RevenueReportSeriesPoint

# TODO update the JSON string below
json = "{}"
# create an instance of RevenueReportSeriesPoint from a JSON string
revenue_report_series_point_instance = RevenueReportSeriesPoint.from_json(json)
# print the JSON string representation of the object
print(RevenueReportSeriesPoint.to_json())

# convert the object into a dict
revenue_report_series_point_dict = revenue_report_series_point_instance.to_dict()
# create an instance of RevenueReportSeriesPoint from a dict
revenue_report_series_point_from_dict = RevenueReportSeriesPoint.from_dict(revenue_report_series_point_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


