# AwsProductTargeting


## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**positive_targeting** | [**AwsProductPositiveTargeting**](AwsProductPositiveTargeting.md) |  | [optional] 

## Example

```python
from suger_sdk_python.models.aws_product_targeting import AwsProductTargeting

# TODO update the JSON string below
json = "{}"
# create an instance of AwsProductTargeting from a JSON string
aws_product_targeting_instance = AwsProductTargeting.from_json(json)
# print the JSON string representation of the object
print(AwsProductTargeting.to_json())

# convert the object into a dict
aws_product_targeting_dict = aws_product_targeting_instance.to_dict()
# create an instance of AwsProductTargeting from a dict
aws_product_targeting_from_dict = AwsProductTargeting.from_dict(aws_product_targeting_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


