# RevenueRecordTaxReceipt


## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**partner** | **str** | Partner is the tax provider that filed the reconciliation group (e.g. \&quot;AVALARA\&quot;, \&quot;STRIPE\&quot;). | [optional] 
**record_code** | **str** | RecordCode is the SALE transaction code (suger-tax-&lt;saleInvoiceId&gt;) the provider filed the group under. | [optional] 
**refund_record_codes** | **Dict[str, str]** | RefundRecordCodes maps each refund invoice id to its ReturnInvoice code (suger-tax-&lt;refundInvoiceId&gt;). A later-period refund files its own ReturnInvoice, so the receipt records the whole reconciled group, not just the sale (PE-11062 T139/D28). Empty/absent when the group is a lone sale. | [optional] 

## Example

```python
from suger_sdk_python.models.revenue_record_tax_receipt import RevenueRecordTaxReceipt

# TODO update the JSON string below
json = "{}"
# create an instance of RevenueRecordTaxReceipt from a JSON string
revenue_record_tax_receipt_instance = RevenueRecordTaxReceipt.from_json(json)
# print the JSON string representation of the object
print(RevenueRecordTaxReceipt.to_json())

# convert the object into a dict
revenue_record_tax_receipt_dict = revenue_record_tax_receipt_instance.to_dict()
# create an instance of RevenueRecordTaxReceipt from a dict
revenue_record_tax_receipt_from_dict = RevenueRecordTaxReceipt.from_dict(revenue_record_tax_receipt_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


