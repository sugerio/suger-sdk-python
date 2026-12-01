# RevenueRecord


## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**amount** | **float** | The revenue amount for the revenue report | [optional] 
**aws_tax_amount** | **float** | AwsTaxAmount is buyer tax collected and remitted by AWS. AWS classifies an AWS_TAX_SHARE row as buyer tax when buyer_transaction_reference_id equals transaction_reference_id. It is informational to the seller and does not affect the seller balance; tax on AWS&#39;s listing-fee seller invoice is stored separately in Info.AwsListingFeeTaxAmount. | [optional] 
**buyer_id** | **str** |  | [optional] 
**channel_fee_amount** | **float** | ChannelFeeAmount is the marketplace commission/fee for this record per F16 / data-model.md. Nullable pointer so partner handlers can leave it unset (post-sync normalization respects nil and skips the URR write, preserving any previous value). Azure derives &#x3D; RevenueUsd − EarningUsd; AWS derives &#x3D; -SUM(AWS_REV_SHARE rows) per invoice relationship; listing-fee tax is stored separately in Info.AwsListingFeeTaxAmount and buyer tax in TaxAmount. GCP derives &#x3D; charges − prepay credits − due vendor. | [optional] 
**collectable_amount** | **float** | The revenue amount that the seller/ISV can collect. | [optional] 
**collected_amount** | **float** |  | [optional] 
**collected_date** | **datetime** |  | [optional] 
**currency** | **str** | The currency of the revenue in ISO 4217 format, such as \&quot;USD\&quot;. | [optional] 
**var_date** | **datetime** | The date for the revenue report | [optional] 
**disburse_amount** | **float** |  | [optional] 
**disburse_date** | **datetime** |  | [optional] 
**entitlement_id** | **str** |  | [optional] 
**id** | **str** |  | [optional] 
**info** | [**RevenueRecordInfo**](RevenueRecordInfo.md) |  | [optional] 
**invoice_amount** | **float** |  | [optional] 
**invoice_date** | **datetime** |  | [optional] 
**organization_id** | **str** |  | [optional] 
**partner** | **str** | The value is from type Partner string | [optional] 
**payment_due_date** | **datetime** |  | [optional] 
**payment_status** | **str** |  | [optional] 
**product_id** | **str** |  | [optional] 
**refund_disburse_amount** | **float** |  | [optional] 
**refund_disburse_date** | **datetime** |  | [optional] 
**refund_invoice_amount** | **float** |  | [optional] 
**refund_invoice_date** | **datetime** |  | [optional] 
**refund_status** | **str** |  | [optional] 
**seller_tax_amount** | **float** | SellerTaxAmount is tax collected by the marketplace and disbursed to the seller, who is responsible for remitting it. | [optional] 
**tax_amount** | **float** |  | [optional] 

## Example

```python
from suger_sdk_python.models.revenue_record import RevenueRecord

# TODO update the JSON string below
json = "{}"
# create an instance of RevenueRecord from a JSON string
revenue_record_instance = RevenueRecord.from_json(json)
# print the JSON string representation of the object
print(RevenueRecord.to_json())

# convert the object into a dict
revenue_record_dict = revenue_record_instance.to_dict()
# create an instance of RevenueRecord from a dict
revenue_record_from_dict = RevenueRecord.from_dict(revenue_record_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


