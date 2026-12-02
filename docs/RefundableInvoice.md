# RefundableInvoice


## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**agreement_id** | **str** |  | [optional] 
**amount_before_tax** | **str** | AmountBeforeTax is the invoice group&#39;s monetary amount before tax (AWS PricingCurrencyAmount.Amount). It equals MaxAdjustmentAmount on an untouched invoice and exceeds it once part of the invoice has already been adjusted, so the console can show the invoice amount without mislabelling the remaining adjustable balance as the invoice total. Zero when AWS omits the field. | [optional] 
**currency_code** | **str** |  | [optional] 
**invoice_id** | **str** |  | [optional] 
**invoice_type** | **str** |  | [optional] 
**invoicing_entity_legal_name** | **str** | InvoicingEntityLegalName is the AWS invoicing entity that issued the invoice (e.g. \&quot;Amazon Web Services EMEA SARL\&quot;), for display and diagnosis. | [optional] 
**issued_time** | **datetime** |  | [optional] 
**kyc_refund_restricted** | **bool** | KycRefundRestricted is true when the invoicing entity requires a KYC-verified user with MFA to refund (AWS EMEA SARL). Suger&#39;s assumed integration role can never be such a user, so the client disables selection and the backend rejects submission; the refund must be done in the AWS Marketplace console. | [optional] 
**max_adjustment_amount** | **str** |  | [optional] 

## Example

```python
from suger_sdk_python.models.refundable_invoice import RefundableInvoice

# TODO update the JSON string below
json = "{}"
# create an instance of RefundableInvoice from a JSON string
refundable_invoice_instance = RefundableInvoice.from_json(json)
# print the JSON string representation of the object
print(RefundableInvoice.to_json())

# convert the object into a dict
refundable_invoice_dict = refundable_invoice_instance.to_dict()
# create an instance of RefundableInvoice from a dict
refundable_invoice_from_dict = RefundableInvoice.from_dict(refundable_invoice_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


