# SnowflakeListingPricingPlan


## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**currency** | **str** |  | [optional] 
**description** | **str** |  | [optional] 
**is_default** | **bool** | Whether the plan is the listing&#39;s default (public) offer. Nil when Snowflake does not report it. | [optional] 
**plan_sub_type** | **str** | For subscriptions INSTALLMENTS or FIXED; for usage PER_QUERY, COMPUTE_POOL_SURCHARGE or CUSTOM_BILLING. | [optional] 
**plan_type** | **str** | SUBSCRIPTION or USAGE. | [optional] 

## Example

```python
from suger_sdk_python.models.snowflake_listing_pricing_plan import SnowflakeListingPricingPlan

# TODO update the JSON string below
json = "{}"
# create an instance of SnowflakeListingPricingPlan from a JSON string
snowflake_listing_pricing_plan_instance = SnowflakeListingPricingPlan.from_json(json)
# print the JSON string representation of the object
print(SnowflakeListingPricingPlan.to_json())

# convert the object into a dict
snowflake_listing_pricing_plan_dict = snowflake_listing_pricing_plan_instance.to_dict()
# create an instance of SnowflakeListingPricingPlan from a dict
snowflake_listing_pricing_plan_from_dict = SnowflakeListingPricingPlan.from_dict(snowflake_listing_pricing_plan_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


