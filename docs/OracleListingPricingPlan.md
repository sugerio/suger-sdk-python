# OracleListingPricingPlan


## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**billing_frequency** | **str** | BillingFrequency is the billing frequency, e.g. MONTHLY (not on METERED plans). | [optional] 
**description** | **str** | Description is the plan description (not on METERED plans). | [optional] 
**dimensions** | [**List[OracleListingUsageDimension]**](OracleListingUsageDimension.md) | Dimensions are the plan&#39;s usage dimensions (USAGE_BASED and HYBRID plans only). | [optional] 
**name** | **str** | Name is the plan name. For METERED plans it is Oracle&#39;s metering unit, e.g. PER_OCPU_LINEAR. | [optional] 
**plan_duration** | **str** | PlanDuration is the plan duration, e.g. ANNUAL (not on METERED plans). | [optional] 
**plan_type** | **str** | PlanType is the raw plan type: FIXED (SaaS plan), METERED, USAGE_BASED or HYBRID. | [optional] 
**rates** | [**List[OracleListingPricingRate]**](OracleListingPricingRate.md) | Rates are the plan&#39;s rates, one per billing currency. | [optional] 

## Example

```python
from suger_sdk_python.models.oracle_listing_pricing_plan import OracleListingPricingPlan

# TODO update the JSON string below
json = "{}"
# create an instance of OracleListingPricingPlan from a JSON string
oracle_listing_pricing_plan_instance = OracleListingPricingPlan.from_json(json)
# print the JSON string representation of the object
print(OracleListingPricingPlan.to_json())

# convert the object into a dict
oracle_listing_pricing_plan_dict = oracle_listing_pricing_plan_instance.to_dict()
# create an instance of OracleListingPricingPlan from a dict
oracle_listing_pricing_plan_from_dict = OracleListingPricingPlan.from_dict(oracle_listing_pricing_plan_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


