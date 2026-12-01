# MeteringUsageRecordReportInfo


## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**aggregated_billable_records** | [**List[AggregatedMeteringUsageRecord]**](AggregatedMeteringUsageRecord.md) | The aggregated billable records from the usage metering API v2. | [optional] 
**aggregated_usage_allocations** | **Dict[str, List[UsageAllocation]]** | The aggregated usage allocations | [optional] 
**alibaba_international_metering_request** | [**GithubComAlibabacloudGoMarketplaceintl20221230ClientPushMeteringDataRequest**](GithubComAlibabacloudGoMarketplaceintl20221230ClientPushMeteringDataRequest.md) | The raw request to call Alibaba International metering service. | [optional] 
**alibaba_international_metering_response** | [**GithubComAlibabacloudGoMarketplaceintl20221230ClientPushMeteringDataResponseBody**](GithubComAlibabacloudGoMarketplaceintl20221230ClientPushMeteringDataResponseBody.md) | The raw response from Alibaba International metering service. | [optional] 
**alibaba_metering_request** | [**GithubComAlibabacloudGoMarket20151101V3ClientPushMeteringDataRequest**](GithubComAlibabacloudGoMarket20151101V3ClientPushMeteringDataRequest.md) | The raw request to call Alibaba metering service. | [optional] 
**alibaba_metering_response** | [**GithubComAlibabacloudGoMarket20151101V3ClientPushMeteringDataResponseBody**](GithubComAlibabacloudGoMarket20151101V3ClientPushMeteringDataResponseBody.md) | The raw response from Alibaba metering service. | [optional] 
**aws_metering_request** | [**AwsMarketplaceMeteringBatchMeterUsageInput**](AwsMarketplaceMeteringBatchMeterUsageInput.md) | The raw request to call AWS metering service. | [optional] 
**aws_metering_response** | [**MarketplacemeteringBatchMeterUsageOutput**](MarketplacemeteringBatchMeterUsageOutput.md) | The raw response from AWS metering service. | [optional] 
**azure_metering_request** | [**AzureMarketplaceMeteringBatchUsageEvent**](AzureMarketplaceMeteringBatchUsageEvent.md) | The raw request to call Azure metering service. | [optional] 
**azure_metering_response** | [**Marketplacemeteringv1BatchUsageEventOkResponse**](Marketplacemeteringv1BatchUsageEventOkResponse.md) | The raw response from Azure metering service. | [optional] 
**commit_amount** | **float** | The amount of the commit if applicable. | [optional] 
**credit_amount** | **float** | The amount of the credit if applicable. | [optional] 
**credit_records** | **Dict[str, float]** | The credit usage records in the map of &lt;DimensionKey, Count&gt; for usage metering API v1. | [optional] 
**decimal_parts** | **Dict[str, float]** | The decimal parts of the usage dimension quantity in the map of &lt;DimensionKey, DecimalPart&gt;, before this usage record report. | [optional] 
**dimension_categories** | **Dict[str, str]** | The categories of the usage records in the map of &lt;DimensionKey, Category&gt;. The dimension category is required when reporting usage records to Alibaba Marketplace. It comes from the metering dimension category. | [optional] 
**dimension_unit_list_price** | **Dict[str, float]** | The public list price of each dimension in the map of &lt;DimensionKey, UnitPrice&gt;. | [optional] 
**dimension_unit_price** | **Dict[str, float]** | The unit price of each dimension in the map of &lt;DimensionKey, UnitPrice&gt;. It can be the negotiated price in the private offer or the public list price. | [optional] 
**end_time** | **datetime** | time in UTC when the UsageRecordReport ends | [optional] 
**gcp_metering_request** | [**GcpMarketplaceMeteringOperation**](GcpMarketplaceMeteringOperation.md) | The raw request to call GCP metering service. | [optional] 
**gcp_metering_response** | [**ServicecontrolReportResponse**](ServicecontrolReportResponse.md) | The raw response from GCP metering service. | [optional] 
**included_records** | **Dict[str, float]** | The included usage records in the map of &lt;DimensionKey, Count&gt; for usage metering API v1. | [optional] 
**message** | **str** |  | [optional] 
**new_decimal_parts** | **Dict[str, float]** | The decimal parts of the usage dimension quantity in the map of &lt;DimensionKey, DecimalPart&gt;, after this usage record report. | [optional] 
**oracle_metering_request** | [**OracleMeteringRequest**](OracleMeteringRequest.md) | Oracle: the raw submitUsageRecords request/response for this report (audit parity with the other partners). Oracle has a synchronous batch API, so one submit per report. | [optional] 
**oracle_metering_response** | [**OracleMeteringResponse**](OracleMeteringResponse.md) |  | [optional] 
**oracle_time_usage_ended** | **str** |  | [optional] 
**oracle_time_usage_started** | **str** | OracleTimeUsageStarted / OracleTimeUsageEnded are the span of the usage this report bills, taken from the contributing groups&#39; usage timestamps, and are what OCI is sent as TimeUsageStarted / TimeUsageEnded. OCI SELF only requires started &lt; ended, so the span needs no hour alignment — that is an AWS/GCP bucket-API requirement, not Oracle&#39;s.  Kept separate from StartTime/EndTime for the same reason as SnowflakeEventTimestamp above: those two are the CreationTime-based usage-record-group status window, and narrowing them to the usage span makes BatchUpdateUsageRecordGroupStatus (and the shared post-metering update) miss the very groups the report claims — a silent zero-row write that leaves them CREATED for the next run to bill again. | [optional] 
**partner** | **str** | The partner where this usage record report is sent to. Such as AWS, AZURE or GCP. | [optional] 
**records_to_report_before_adjustment_at_list_price** | **Dict[str, float]** | The usage records to report before the adjustment by the commit with additional usage at list price, in the map of &lt;DimensionKey, Count&gt;. | [optional] 
**reported_records** | **Dict[str, float]** | The reported usage records in the map of &lt;DimensionKey, Count&gt; for usage metering API v1. | [optional] 
**snowflake_event_timestamp** | **str** | SnowflakeEventTimestamp is the report-generation time (now) captured when the report is aggregated; the reporter grounds it to the hour to derive a stable, recent event_timestamp for SYSTEM$CREATE_MARKETPLACE_CHARGE — never a customer-supplied usage time, which could exceed Snowflake&#39;s 6h backfill window. Kept separate from EndTime so the CreationTime-based usage-record-group status window stays correct. | [optional] 
**snowflake_metering_charges** | [**List[SnowflakeMeteringCharge]**](SnowflakeMeteringCharge.md) | Per-event SYSTEM$CREATE_MARKETPLACE_CHARGE calls emitted for this report. Snowflake has no batch metering API, so one entry is recorded per dimension. | [optional] 
**start_time** | **datetime** | time in UTC when the UsageRecordReport starts | [optional] 
**status** | [**UsageRecordReportStatus**](UsageRecordReportStatus.md) |  | [optional] 
**usage_record_group_ids** | **List[str]** | The IDs of UsageRecordGroups aggregated in this UsageRecordReport. | [optional] 
**used_commit_amount** | **float** | The amount of the used commit before this usage record report if applicable. | [optional] 
**used_commit_amount_increment** | **float** | The amount of the used commit increment in this usage record report if applicable. | [optional] 
**used_credit_amount** | **float** | The amount of the used credit before this usage record report if applicable. | [optional] 
**used_credit_amount_increment** | **float** | The amount of the used credit increment in this usage record report if applicable. | [optional] 

## Example

```python
from suger_sdk_python.models.metering_usage_record_report_info import MeteringUsageRecordReportInfo

# TODO update the JSON string below
json = "{}"
# create an instance of MeteringUsageRecordReportInfo from a JSON string
metering_usage_record_report_info_instance = MeteringUsageRecordReportInfo.from_json(json)
# print the JSON string representation of the object
print(MeteringUsageRecordReportInfo.to_json())

# convert the object into a dict
metering_usage_record_report_info_dict = metering_usage_record_report_info_instance.to_dict()
# create an instance of MeteringUsageRecordReportInfo from a dict
metering_usage_record_report_info_from_dict = MeteringUsageRecordReportInfo.from_dict(metering_usage_record_report_info_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


