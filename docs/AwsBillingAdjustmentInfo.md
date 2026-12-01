# AwsBillingAdjustmentInfo


## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**adjustment_amount_before_tax** | **str** |  | [optional] 
**agreement_id** | **str** |  | [optional] 
**aws_denial_reason** | [**StructsAwsDenialReason**](StructsAwsDenialReason.md) |  | [optional] 
**client_token** | **str** |  | [optional] 
**currency_code** | **str** |  | [optional] 
**description** | **str** |  | [optional] 
**max_adjustment_amount** | **str** |  | [optional] 
**original_invoice_id** | **str** |  | [optional] 
**reason_code** | [**BillingRefundReasonCode**](BillingRefundReasonCode.md) |  | [optional] 

## Example

```python
from suger_sdk_python.models.aws_billing_adjustment_info import AwsBillingAdjustmentInfo

# TODO update the JSON string below
json = "{}"
# create an instance of AwsBillingAdjustmentInfo from a JSON string
aws_billing_adjustment_info_instance = AwsBillingAdjustmentInfo.from_json(json)
# print the JSON string representation of the object
print(AwsBillingAdjustmentInfo.to_json())

# convert the object into a dict
aws_billing_adjustment_info_dict = aws_billing_adjustment_info_instance.to_dict()
# create an instance of AwsBillingAdjustmentInfo from a dict
aws_billing_adjustment_info_from_dict = AwsBillingAdjustmentInfo.from_dict(aws_billing_adjustment_info_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


