# PaymentInstallment


## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**amount** | **float** | The amount the buyer has paid for this installment. If there is a discount off the original price, the amount is the discounted price. | [optional] 
**charge_on** | **datetime** | When the buyer will be charged for this installment. If it is null, the buyer will be charged on the effective date of the entitlement. | [optional] 
**charge_on_str** | **str** | The charge on date in string format. It is used for front-end display only. | [optional] 
**credit** | **float** | Used in GCP Marketplace private offer as one-time credit. Default as zero if there is no credit. | [optional] 
**discount_group_applications** | [**List[OfferDiscountGroupApplication]**](OfferDiscountGroupApplication.md) | DiscountGroupApplications is the per-installment tag-based discount configuration (front-end-computed, backend store-only). It mirrors OfferInfo.DiscountGroupApplications but is scoped to this installment so GCP PREPAY offers can carry different metric discounts per installment under the dimension-tag (\&quot;ON\&quot;) mode. It is an audit / re-render / re-resolve input — NOT the price source of truth (the submitted price is SkuDiscounts + DiscountPercentage).  Unlike the offer-level OfferInfo.DiscountGroupApplications (retained across marketplace sync), this per-installment field is BEST-EFFORT: preserved on Suger-side info writes (draft save / edit), but the GCP marketplace-sync path rebuilds PaymentInstallments from GCP-derived fields and may drop it. After such a sync the panel re-hydrates flat from SkuDiscounts, so the price is always correct and only the group-structure fidelity degrades. Do not assume durability through GCP sync. | [optional] 
**discount_percentage** | **float** | The discount percentage off the original price. For GCP Marketplace, it can be discount off the commitment amount or discount off the usage price. The value is between 0 to 100. For example, 20 means 20% off. Absent if it was never set; a saved 0 is returned as 0. | [optional] 
**invoice_on_acceptance** | **bool** | For AWS agreement-based offers, invoice on acceptance instead of on a fixed date. The charge date is resolved to UTC today when the draft is submitted. | [optional] 
**original_amount** | **float** | The original amount before discount if there is a discount off the original price. nil if there is no discount. | [optional] 
**previous_credit_balance_policy** | [**GcpPreviousCreditBalancePolicy**](GcpPreviousCreditBalancePolicy.md) | PreviousCreditBalancePolicy decides whether the unused commitment balance and free credit carried from the PRIOR installment survive into this one. GCP exposes it as a property of the commitment, so it only applies to a committed-use (CUD) usage plan on Custom payment recurrence; it is meaningless on the first installment, which has no prior balance.  The empty zero value is equivalent to GcpPreviousCreditBalancePolicy_UNSPECIFIED — every offer predating this field carries it, and both mean the balance rolls over. | [optional] 
**sku_discounts** | [**List[GcpOfferSkuDiscount]**](GcpOfferSkuDiscount.md) | SkuDiscounts contains per-metric discount percentages for GCP marketplace offers (PREPAY). Each entry specifies a discount for a specific usage metric identified by its metricId (from the plan&#39;s priceInfo.usageFees). When specified, these per-SKU discounts are applied instead of the general DiscountPercentage for the corresponding metrics. The general DiscountPercentage still applies to metrics not listed in SkuDiscounts. | [optional] 

## Example

```python
from suger_sdk_python.models.payment_installment import PaymentInstallment

# TODO update the JSON string below
json = "{}"
# create an instance of PaymentInstallment from a JSON string
payment_installment_instance = PaymentInstallment.from_json(json)
# print the JSON string representation of the object
print(PaymentInstallment.to_json())

# convert the object into a dict
payment_installment_dict = payment_installment_instance.to_dict()
# create an instance of PaymentInstallment from a dict
payment_installment_from_dict = PaymentInstallment.from_dict(payment_installment_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


