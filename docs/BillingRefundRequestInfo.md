# BillingRefundRequestInfo


## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**aws_billing_adjustment** | [**AwsBillingAdjustmentInfo**](AwsBillingAdjustmentInfo.md) |  | [optional] 

## Example

```python
from suger_sdk_python.models.billing_refund_request_info import BillingRefundRequestInfo

# TODO update the JSON string below
json = "{}"
# create an instance of BillingRefundRequestInfo from a JSON string
billing_refund_request_info_instance = BillingRefundRequestInfo.from_json(json)
# print the JSON string representation of the object
print(BillingRefundRequestInfo.to_json())

# convert the object into a dict
billing_refund_request_info_dict = billing_refund_request_info_instance.to_dict()
# create an instance of BillingRefundRequestInfo from a dict
billing_refund_request_info_from_dict = BillingRefundRequestInfo.from_dict(billing_refund_request_info_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


