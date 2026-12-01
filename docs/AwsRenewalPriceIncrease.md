# AwsRenewalPriceIncrease


## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**fixed_percentage** | **str** | when Type&#x3D;&#x3D;\&quot;FixedPercentage\&quot;, e.g. \&quot;5.00\&quot; | [optional] 
**percentage_range** | [**AwsPercentageRange**](AwsPercentageRange.md) | when Type&#x3D;&#x3D;\&quot;PercentageRange\&quot; | [optional] 
**type** | **str** | \&quot;NoIncrease\&quot; | \&quot;FixedPercentage\&quot; | \&quot;PercentageRange\&quot; | [optional] 

## Example

```python
from suger_sdk_python.models.aws_renewal_price_increase import AwsRenewalPriceIncrease

# TODO update the JSON string below
json = "{}"
# create an instance of AwsRenewalPriceIncrease from a JSON string
aws_renewal_price_increase_instance = AwsRenewalPriceIncrease.from_json(json)
# print the JSON string representation of the object
print(AwsRenewalPriceIncrease.to_json())

# convert the object into a dict
aws_renewal_price_increase_dict = aws_renewal_price_increase_instance.to_dict()
# create an instance of AwsRenewalPriceIncrease from a dict
aws_renewal_price_increase_from_dict = AwsRenewalPriceIncrease.from_dict(aws_renewal_price_increase_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


