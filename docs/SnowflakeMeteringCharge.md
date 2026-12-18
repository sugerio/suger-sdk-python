# SnowflakeMeteringCharge


## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**additional_data** | **str** |  | [optional] 
**billed_amount** | **float** | BilledAmount is what the consumer was billed, once the charge is CHARGED. | [optional] 
**charge_status** | **str** | The fields below are written by the usage record report status sync from the matching MARKETPLACE_PROVIDER_USAGE_EVENTS row; they are empty until Snowflake has persisted the charge.  ChargeStatus is the consumer-side validation outcome: PENDING, CHARGED or REJECTED. | [optional] 
**consumer_identifier** | **str** |  | [optional] 
**event_name** | **str** |  | [optional] 
**event_timestamp_ms** | **int** |  | [optional] 
**listing_global_name** | **str** |  | [optional] 
**rejection_reason** | **str** | RejectionReason is why the consumer rejected the charge, when it did. | [optional] 
**result** | **str** | Result is \&quot;true\&quot; on success, otherwise the Snowflake error text or skip reason. | [optional] 
**skipped** | **bool** | Skipped is true when the dimension was not sent (unmapped to catalog, or units &lt;&#x3D; 0). | [optional] 
**units** | **float** |  | [optional] 

## Example

```python
from suger_sdk_python.models.snowflake_metering_charge import SnowflakeMeteringCharge

# TODO update the JSON string below
json = "{}"
# create an instance of SnowflakeMeteringCharge from a JSON string
snowflake_metering_charge_instance = SnowflakeMeteringCharge.from_json(json)
# print the JSON string representation of the object
print(SnowflakeMeteringCharge.to_json())

# convert the object into a dict
snowflake_metering_charge_dict = snowflake_metering_charge_instance.to_dict()
# create an instance of SnowflakeMeteringCharge from a dict
snowflake_metering_charge_from_dict = SnowflakeMeteringCharge.from_dict(snowflake_metering_charge_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


