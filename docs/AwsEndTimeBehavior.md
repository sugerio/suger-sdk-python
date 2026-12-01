# AwsEndTimeBehavior


## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**reason_code** | **str** | e.g. PROPOSER_RENEW_OPTED_OUT | ACCEPTOR_RENEW_OPTED_OUT | NO_RENEWAL_TERM | RENEWAL_LIMIT_EXHAUSTED | [optional] 
**renewal_summary** | [**AwsRenewalSummary**](AwsRenewalSummary.md) |  | [optional] 
**type** | **str** | \&quot;RENEW\&quot; | \&quot;REPLACE\&quot; | \&quot;EXPIRE\&quot; | [optional] 

## Example

```python
from suger_sdk_python.models.aws_end_time_behavior import AwsEndTimeBehavior

# TODO update the JSON string below
json = "{}"
# create an instance of AwsEndTimeBehavior from a JSON string
aws_end_time_behavior_instance = AwsEndTimeBehavior.from_json(json)
# print the JSON string representation of the object
print(AwsEndTimeBehavior.to_json())

# convert the object into a dict
aws_end_time_behavior_dict = aws_end_time_behavior_instance.to_dict()
# create an instance of AwsEndTimeBehavior from a dict
aws_end_time_behavior_from_dict = AwsEndTimeBehavior.from_dict(aws_end_time_behavior_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


