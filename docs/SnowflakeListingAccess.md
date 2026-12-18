# SnowflakeListingAccess


## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**access_end_on** | **datetime** | When the subscription term ends. Nil for usage-based plans. | [optional] 
**consumer_account_locator** | **str** |  | [optional] 
**consumer_account_name** | **str** |  | [optional] 
**consumer_organization_name** | **str** |  | [optional] 
**consumer_snowflake_region** | **str** |  | [optional] 
**current_pricing_plan** | [**SnowflakeListingPricingPlan**](SnowflakeListingPricingPlan.md) |  | [optional] 
**current_pricing_plan_end_on** | **datetime** |  | [optional] 
**current_pricing_plan_start_on** | **datetime** |  | [optional] 
**event_date** | **datetime** | When Snowflake wrote the row (the change event time). | [optional] 
**is_consumer_auto_renewal_enabled** | **bool** | Whether the consumer enabled auto-renewal (subscription plans only). | [optional] 
**listing_display_name** | **str** |  | [optional] 
**listing_global_name** | **str** |  | [optional] 
**listing_name** | **str** |  | [optional] 
**purchase_state** | **str** | The consumer&#39;s access state: TRIAL, PURCHASED, EXPIRED or DELETED. | [optional] 
**trial_end_on** | **datetime** |  | [optional] 

## Example

```python
from suger_sdk_python.models.snowflake_listing_access import SnowflakeListingAccess

# TODO update the JSON string below
json = "{}"
# create an instance of SnowflakeListingAccess from a JSON string
snowflake_listing_access_instance = SnowflakeListingAccess.from_json(json)
# print the JSON string representation of the object
print(SnowflakeListingAccess.to_json())

# convert the object into a dict
snowflake_listing_access_dict = snowflake_listing_access_instance.to_dict()
# create an instance of SnowflakeListingAccess from a dict
snowflake_listing_access_from_dict = SnowflakeListingAccess.from_dict(snowflake_listing_access_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


