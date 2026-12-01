# AzureMarketplacePriceAndAvailabilityRecurrentPriceItem


## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**billing_frequency** | [**AzureMarketplaceTerm**](AzureMarketplaceTerm.md) | billingFrequency defines the frequency of the billing for recurring price. | [optional] 
**billing_term** | [**AzureMarketplaceTerm**](AzureMarketplaceTerm.md) |  | [optional] 
**contract_duration** | [**AzureMarketplaceTerm**](AzureMarketplaceTerm.md) | contractDuration defines the duration of the contract: month terms 1-120 (excluding multiples of 12 — use the year unit instead) or year terms 1-10. Custom (non-plan-derived) values require the early-access pricing schema 2026-07-01-preview1. | [optional] 
**flexible_schedule** | [**AzureMarketplacePriceFlexibleSchedule**](AzureMarketplacePriceFlexibleSchedule.md) | flexibleSchedule defines the payment installments for flexible billing. | [optional] 
**payment_option** | [**AzureMarketplaceTerm**](AzureMarketplaceTerm.md) |  | [optional] 
**price_per_payment_in_usd** | **float** | Using omitempty | [optional] 
**prices** | [**List[AzureMarketplacePrice]**](AzureMarketplacePrice.md) |  | [optional] 
**renewal_behavior** | **str** | renewalBehavior controls what the subscription renews into when its term ends (pricing schema 2026-07-01, SaaS only). Values: \&quot;renewToPrivateOffer\&quot; (renew on the private offer terms while it is active, then fall back to the selected public offer term), \&quot;renewToPublicOffer\&quot; (renew directly to the selected public offer term). The 2026-07-01-preview1 names renewToBaseAtEndOfPrivateOffer / renewToBaseAtEndOfSubscription are accepted on input and normalized to the GA values on write. Pair it with renewalContractDuration (the term the subscription renews into, which must be a term published on the base public plan) and renewalBillingFrequency (a billing frequency published with that term: month or year — flexible is not allowed for a renewal). All three travel together; payloads carrying them are stamped with the 2026-07-01 pricing schema. | [optional] 
**renewal_billing_frequency** | [**AzureMarketplaceTerm**](AzureMarketplaceTerm.md) |  | [optional] 
**renewal_contract_duration** | [**AzureMarketplaceTerm**](AzureMarketplaceTerm.md) |  | [optional] 

## Example

```python
from suger_sdk_python.models.azure_marketplace_price_and_availability_recurrent_price_item import AzureMarketplacePriceAndAvailabilityRecurrentPriceItem

# TODO update the JSON string below
json = "{}"
# create an instance of AzureMarketplacePriceAndAvailabilityRecurrentPriceItem from a JSON string
azure_marketplace_price_and_availability_recurrent_price_item_instance = AzureMarketplacePriceAndAvailabilityRecurrentPriceItem.from_json(json)
# print the JSON string representation of the object
print(AzureMarketplacePriceAndAvailabilityRecurrentPriceItem.to_json())

# convert the object into a dict
azure_marketplace_price_and_availability_recurrent_price_item_dict = azure_marketplace_price_and_availability_recurrent_price_item_instance.to_dict()
# create an instance of AzureMarketplacePriceAndAvailabilityRecurrentPriceItem from a dict
azure_marketplace_price_and_availability_recurrent_price_item_from_dict = AzureMarketplacePriceAndAvailabilityRecurrentPriceItem.from_dict(azure_marketplace_price_and_availability_recurrent_price_item_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


