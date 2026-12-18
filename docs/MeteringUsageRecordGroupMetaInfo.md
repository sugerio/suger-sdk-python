# MeteringUsageRecordGroupMetaInfo


## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**skip_validation** | **bool** | If it is true, the validation of the usage record group is skipped. | [optional] 
**billable_records** | [**List[MeteringUsageRecord]**](MeteringUsageRecord.md) | for usage metering API v2 | [optional] 
**chargebee_credit_amount** | **float** | The credit this record granted, as a Chargebee currency amount, added to the entitlement term&#39;s credit as-is. Set only on credit markers. | [optional] 
**chargebee_credit_granted** | **bool** | Whether the credit in ChargebeeCreditAmount was actually granted on the entitlement term. The marker is written before the grant, so a record carrying an amount with this false is an interrupted grant that the next sync completes rather than leaving the buyer over-billed. | [optional] 
**chargebee_cumulative_amount** | **float** | The running total accounted for so far for the window, major units. Settlement lowers it to the net invoiced figure, so it is not what the live step diffs against. | [optional] 
**chargebee_gross_amount** | **float** | The gross Chargebee figure this record was built from, major units. The live counter is gross and never moves when a discount or a void lowers the cumulative, so the live step diffs against this to tell real new usage from an accounting adjustment. | [optional] 
**chargebee_invoice_id** | **str** | The Chargebee invoice this record settled. Empty on records the hourly step wrote, which read the usage counter before any invoice existed. | [optional] 
**chargebee_metered_item_price_id** | **str** | The Chargebee metered addon item price the usage belongs to. | [optional] 
**chargebee_subscription_id** | **str** | The Chargebee subscription the usage belongs to. Set on records with source CHARGEBEE. | [optional] 
**chargebee_usage_date_from** | **int** | The start of the Chargebee billing window as unix seconds, matched as an integer. | [optional] 
**erp_invoice_id** | **str** | ERP invoice ID for tracking usage against external ERP service. | [optional] 
**lago_amount** | **float** | The lago amount (in dollars) of the customer. This field keeps the largest of the monthly amount. So it can only be updated when the invoice month increases. | [optional] 
**lago_subscription_id** | **str** | The lago subscription ID of the customer. | [optional] 
**lago_usage_start_time** | **datetime** | The lago usage start time of the customer usage. | [optional] 
**metronome_contract_ids** | **List[str]** | The Metronome contracts whose usage this quantity record holds; several can go to one entitlement in one hour. | [optional] 
**metronome_customer_plan_id** | **str** | The Metronome customer plan whose usage this quantity record holds. | [optional] 
**metronome_daily_cost_amount** | **float** | The metronome daily cost amount (in dollars) of the customer. | [optional] 
**metronome_invoice_credit_back** | **bool** | Whether the metronome invoice has been credited back. | [optional] 
**metronome_invoice_credit_back_amount** | **float** | The metronome invoice amount (in dollars) of the customer. | [optional] 
**metronome_invoice_id** | **str** | The metronome invoice ID of the customer. | [optional] 
**metronome_monthly_invoice_amount** | **float** | The metronome monthly invoice amount (in dollars) of the customer. This field keeps the largest amount of the invoice month. So it can only be updated when the invoice month increases. | [optional] 
**metronome_monthly_invoice_amount_adjusted** | **float** | The metronome monthly invoice amount (in dollars) of the customer, which is adjusted by the seller. This field is populated only when the invoice amount is decreased by the seller via credit granting. | [optional] 
**orb_invoice_credit_back** | **bool** | Whether the void orb invoice has been credited back. | [optional] 
**orb_invoice_credit_back_amount** | **float** | The credited-back amount (in dollars) for a voided orb invoice. | [optional] 
**orb_invoice_id** | **str** | The orb invoice ID of the customer. | [optional] 
**orb_subscription_ids** | **List[str]** | The Orb subscriptions whose usage this record holds. Set on records with source ORB. | [optional] 
**origin_records** | **Dict[str, float]** | The original records reported by the customer before conversion. If no dimension mapping is applied, this field is the same as the records field. | [optional] 
**report_error_message** | **str** | The marketplace error from the hourly report that last failed for this group, or the reason Snowflake rejected its charge. Set when the group becomes REPORT_FAILED or REJECTED and cleared on the next status change. | [optional] 
**source** | [**UsageRecordGroupSource**](UsageRecordGroupSource.md) | The source of the usage record group. Can be from Suger API or other third party services, such as Metronome. | [optional] 
**stripe_invoice_id** | **str** |  | [optional] 
**stripe_period_end_time** | **datetime** | The stripe period end time of the summary or invoice. UTC time in format \&quot;YYYY-MM-DDTHH:MM:SSZ\&quot;. | [optional] 
**stripe_period_start_time** | **datetime** | The stripe period start time of the summary or invoice. UTC time in format \&quot;YYYY-MM-DDTHH:MM:SSZ\&quot;. | [optional] 
**stripe_subscription_item_id** | **str** |  | [optional] 
**stripe_usage_record_summary_id** | **str** |  | [optional] 
**stripe_usage_record_summary_total_usage** | **int** |  | [optional] 
**timestamp** | **datetime** | The timestamp (UTC) of when the usage records were generated. Optional, if not provided, the current report timestamp will be used. | [optional] 
**usage_allocations** | **Dict[str, List[UsageAllocation]]** | usage allocation information, dimension key -&gt; UsageAllocation array. Only supported for AWS marketplace usage metering at this moment. | [optional] 

## Example

```python
from suger_sdk_python.models.metering_usage_record_group_meta_info import MeteringUsageRecordGroupMetaInfo

# TODO update the JSON string below
json = "{}"
# create an instance of MeteringUsageRecordGroupMetaInfo from a JSON string
metering_usage_record_group_meta_info_instance = MeteringUsageRecordGroupMetaInfo.from_json(json)
# print the JSON string representation of the object
print(MeteringUsageRecordGroupMetaInfo.to_json())

# convert the object into a dict
metering_usage_record_group_meta_info_dict = metering_usage_record_group_meta_info_instance.to_dict()
# create an instance of MeteringUsageRecordGroupMetaInfo from a dict
metering_usage_record_group_meta_info_from_dict = MeteringUsageRecordGroupMetaInfo.from_dict(metering_usage_record_group_meta_info_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


