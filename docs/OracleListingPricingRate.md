# OracleListingPricingRate


## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**currency** | **str** | Currency is the ISO-4217 billing currency, e.g. USD. | [optional] 
**rate** | **float** | Rate is the price in that currency. | [optional] 

## Example

```python
from suger_sdk_python.models.oracle_listing_pricing_rate import OracleListingPricingRate

# TODO update the JSON string below
json = "{}"
# create an instance of OracleListingPricingRate from a JSON string
oracle_listing_pricing_rate_instance = OracleListingPricingRate.from_json(json)
# print the JSON string representation of the object
print(OracleListingPricingRate.to_json())

# convert the object into a dict
oracle_listing_pricing_rate_dict = oracle_listing_pricing_rate_instance.to_dict()
# create an instance of OracleListingPricingRate from a dict
oracle_listing_pricing_rate_from_dict = OracleListingPricingRate.from_dict(oracle_listing_pricing_rate_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


