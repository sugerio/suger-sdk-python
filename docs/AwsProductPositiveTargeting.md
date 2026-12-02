# AwsProductPositiveTargeting


## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**buyer_accounts** | **List[str]** | BuyerAccounts are 12-digit AWS account IDs allowed to view the Limited-visibility product. | [optional] 

## Example

```python
from suger_sdk_python.models.aws_product_positive_targeting import AwsProductPositiveTargeting

# TODO update the JSON string below
json = "{}"
# create an instance of AwsProductPositiveTargeting from a JSON string
aws_product_positive_targeting_instance = AwsProductPositiveTargeting.from_json(json)
# print the JSON string representation of the object
print(AwsProductPositiveTargeting.to_json())

# convert the object into a dict
aws_product_positive_targeting_dict = aws_product_positive_targeting_instance.to_dict()
# create an instance of AwsProductPositiveTargeting from a dict
aws_product_positive_targeting_from_dict = AwsProductPositiveTargeting.from_dict(aws_product_positive_targeting_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


