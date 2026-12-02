# AwsRenewalTermTemplate


## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**payment_schedule** | [**List[AwsRenewalScheduleEntry]**](AwsRenewalScheduleEntry.md) |  | [optional] 
**type** | **str** | \&quot;PaymentScheduleTermTemplate\&quot; | [optional] 

## Example

```python
from suger_sdk_python.models.aws_renewal_term_template import AwsRenewalTermTemplate

# TODO update the JSON string below
json = "{}"
# create an instance of AwsRenewalTermTemplate from a JSON string
aws_renewal_term_template_instance = AwsRenewalTermTemplate.from_json(json)
# print the JSON string representation of the object
print(AwsRenewalTermTemplate.to_json())

# convert the object into a dict
aws_renewal_term_template_dict = aws_renewal_term_template_instance.to_dict()
# create an instance of AwsRenewalTermTemplate from a dict
aws_renewal_term_template_from_dict = AwsRenewalTermTemplate.from_dict(aws_renewal_term_template_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


