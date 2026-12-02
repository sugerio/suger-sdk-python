# OracleOfferPricing


## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**billing_cycle** | **str** | BillingCycle is the billing frequency, e.g. ONE_TIME. | [optional] 
**currency_type** | **str** | CurrencyType is the ISO-4217 currency code, e.g. USD. | [optional] 
**total_amount** | **int** | TotalAmount is the total amount the offer costs. | [optional] 

## Example

```python
from suger_sdk_python.models.oracle_offer_pricing import OracleOfferPricing

# TODO update the JSON string below
json = "{}"
# create an instance of OracleOfferPricing from a JSON string
oracle_offer_pricing_instance = OracleOfferPricing.from_json(json)
# print the JSON string representation of the object
print(OracleOfferPricing.to_json())

# convert the object into a dict
oracle_offer_pricing_dict = oracle_offer_pricing_instance.to_dict()
# create an instance of OracleOfferPricing from a dict
oracle_offer_pricing_from_dict = OracleOfferPricing.from_dict(oracle_offer_pricing_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


