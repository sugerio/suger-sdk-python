# LibBillingGcpChargeUsage


## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**abandoned** | **float** |  | [optional] 
**account_id** | **str** |  | [optional] 
**buyer_id** | **str** |  | [optional] 
**charges** | **float** |  | [optional] 
**currency** | **str** |  | [optional] 
**due_vendor** | **float** |  | [optional] 
**entitlement_id** | **str** |  | [optional] 
**fee_evidence_complete** | **bool** |  | [optional] 
**google_entity** | **str** |  | [optional] 
**insight_account_id** | **str** |  | [optional] 
**offer_id** | **str** |  | [optional] 
**ordinal** | **int** |  | [optional] 
**organization_id** | **str** |  | [optional] 
**payment_schedule** | **str** |  | [optional] 
**payment_type** | **str** |  | [optional] 
**postpay_credits** | **float** |  | [optional] 
**prepay_credits** | **float** |  | [optional] 
**probation_end** | **str** |  | [optional] 
**probation_start** | **str** |  | [optional] 
**product_id** | **str** |  | [optional] 
**refund_balance_deducted_this_month** | **float** |  | [optional] 
**refund_balance_outstanding** | **float** |  | [optional] 
**refund_end** | **str** |  | [optional] 
**refund_reason** | **str** |  | [optional] 
**refund_start** | **str** |  | [optional] 
**released** | **float** |  | [optional] 
**report_date** | **str** |  | [optional] 
**reseller_discount** | **float** |  | [optional] 
**resource** | **str** |  | [optional] 
**sku** | **str** |  | [optional] 
**trial_use** | **float** |  | [optional] 
**unit** | **str** |  | [optional] 
**usage** | **float** |  | [optional] 
**used_by** | **str** |  | [optional] 
**withheld** | **float** |  | [optional] 

## Example

```python
from suger_sdk_python.models.lib_billing_gcp_charge_usage import LibBillingGcpChargeUsage

# TODO update the JSON string below
json = "{}"
# create an instance of LibBillingGcpChargeUsage from a JSON string
lib_billing_gcp_charge_usage_instance = LibBillingGcpChargeUsage.from_json(json)
# print the JSON string representation of the object
print(LibBillingGcpChargeUsage.to_json())

# convert the object into a dict
lib_billing_gcp_charge_usage_dict = lib_billing_gcp_charge_usage_instance.to_dict()
# create an instance of LibBillingGcpChargeUsage from a dict
lib_billing_gcp_charge_usage_from_dict = LibBillingGcpChargeUsage.from_dict(lib_billing_gcp_charge_usage_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


