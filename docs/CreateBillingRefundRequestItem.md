# CreateBillingRefundRequestItem


## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**adjustment_amount** | **float** |  | 
**agreement_id** | **str** | AgreementID is the marketplace agreement (billing term) the invoice belongs to. Optional: omit it for the entitlement&#39;s current billing term. | [optional] 
**currency_code** | **str** |  | [optional] 
**original_invoice_id** | **str** |  | 

## Example

```python
from suger_sdk_python.models.create_billing_refund_request_item import CreateBillingRefundRequestItem

# TODO update the JSON string below
json = "{}"
# create an instance of CreateBillingRefundRequestItem from a JSON string
create_billing_refund_request_item_instance = CreateBillingRefundRequestItem.from_json(json)
# print the JSON string representation of the object
print(CreateBillingRefundRequestItem.to_json())

# convert the object into a dict
create_billing_refund_request_item_dict = create_billing_refund_request_item_instance.to_dict()
# create an instance of CreateBillingRefundRequestItem from a dict
create_billing_refund_request_item_from_dict = CreateBillingRefundRequestItem.from_dict(create_billing_refund_request_item_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


