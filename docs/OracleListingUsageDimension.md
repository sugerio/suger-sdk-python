# OracleListingUsageDimension


## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**billing_frequency** | **str** | BillingFrequency is the dimension&#39;s billing frequency, e.g. MONTHLY. | [optional] 
**description** | **str** | Description is the dimension description. | [optional] 
**included_quantity** | **float** | IncludedQuantity is the quantity included before overage rates apply. | [optional] 
**metric_type** | **str** | MetricType is the raw metric type that measures usage for the dimension. | [optional] 
**name** | **str** | Name is the dimension name. | [optional] 
**rates** | [**List[OracleListingPricingRate]**](OracleListingPricingRate.md) | Rates are the dimension&#39;s rates, one per billing currency. | [optional] 

## Example

```python
from suger_sdk_python.models.oracle_listing_usage_dimension import OracleListingUsageDimension

# TODO update the JSON string below
json = "{}"
# create an instance of OracleListingUsageDimension from a JSON string
oracle_listing_usage_dimension_instance = OracleListingUsageDimension.from_json(json)
# print the JSON string representation of the object
print(OracleListingUsageDimension.to_json())

# convert the object into a dict
oracle_listing_usage_dimension_dict = oracle_listing_usage_dimension_instance.to_dict()
# create an instance of OracleListingUsageDimension from a dict
oracle_listing_usage_dimension_from_dict = OracleListingUsageDimension.from_dict(oracle_listing_usage_dimension_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


