# AwsRenewalTerm


## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**adjustment_deadline** | **str** | ISO-8601, anchored to agreement end; absent for FixedPercentage | [optional] 
**configuration** | [**AwsRenewalTermConfiguration**](AwsRenewalTermConfiguration.md) | buyer opt-in, kept nested (NOT flattened) | [optional] 
**lockout_period** | **str** | ISO-8601 duration, e.g. \&quot;P30D\&quot; | [optional] 
**max_renewals** | **int** | nil &#x3D; unlimited (indefinite) | [optional] 
**price_increase** | [**AwsRenewalPriceIncrease**](AwsRenewalPriceIncrease.md) |  | [optional] 
**term_templates** | [**List[AwsRenewalTermTemplate]**](AwsRenewalTermTemplate.md) |  | [optional] 
**type** | **str** |  | [optional] 

## Example

```python
from suger_sdk_python.models.aws_renewal_term import AwsRenewalTerm

# TODO update the JSON string below
json = "{}"
# create an instance of AwsRenewalTerm from a JSON string
aws_renewal_term_instance = AwsRenewalTerm.from_json(json)
# print the JSON string representation of the object
print(AwsRenewalTerm.to_json())

# convert the object into a dict
aws_renewal_term_dict = aws_renewal_term_instance.to_dict()
# create an instance of AwsRenewalTerm from a dict
aws_renewal_term_from_dict = AwsRenewalTerm.from_dict(aws_renewal_term_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


