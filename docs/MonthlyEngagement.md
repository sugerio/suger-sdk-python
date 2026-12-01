# MonthlyEngagement


## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**cosell_deals** | **int** | CosellDeals is the number of referrals created in this month. | [optional] 
**opportunity_activity** | **int** | OpportunityActivity is the number of opportunities with activity in this month. | [optional] 
**period** | **str** | Period is the month in YYYY-MM format (e.g., \&quot;2024-01\&quot;). | [optional] 

## Example

```python
from suger_sdk_python.models.monthly_engagement import MonthlyEngagement

# TODO update the JSON string below
json = "{}"
# create an instance of MonthlyEngagement from a JSON string
monthly_engagement_instance = MonthlyEngagement.from_json(json)
# print the JSON string representation of the object
print(MonthlyEngagement.to_json())

# convert the object into a dict
monthly_engagement_dict = monthly_engagement_instance.to_dict()
# create an instance of MonthlyEngagement from a dict
monthly_engagement_from_dict = MonthlyEngagement.from_dict(monthly_engagement_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


