# AwsRenewalScheduleEntry


## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**charge_date_offset** | **str** | ISO-8601 duration, e.g. \&quot;P3M\&quot; / \&quot;P90D\&quot; | [optional] 
**charge_percentage** | **str** | \&quot;%\&quot; of TCV; Σ &#x3D; 100 | [optional] 
**day_of_month** | **int** | 1–31; clamps to month end | [optional] 

## Example

```python
from suger_sdk_python.models.aws_renewal_schedule_entry import AwsRenewalScheduleEntry

# TODO update the JSON string below
json = "{}"
# create an instance of AwsRenewalScheduleEntry from a JSON string
aws_renewal_schedule_entry_instance = AwsRenewalScheduleEntry.from_json(json)
# print the JSON string representation of the object
print(AwsRenewalScheduleEntry.to_json())

# convert the object into a dict
aws_renewal_schedule_entry_dict = aws_renewal_schedule_entry_instance.to_dict()
# create an instance of AwsRenewalScheduleEntry from a dict
aws_renewal_schedule_entry_from_dict = AwsRenewalScheduleEntry.from_dict(aws_renewal_schedule_entry_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


