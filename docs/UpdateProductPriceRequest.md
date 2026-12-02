# UpdateProductPriceRequest


## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**plans** | [**List[UnifiedPlan]**](UnifiedPlan.md) | Plans is the set of plans to update. AWS uses exactly one (planId omitted); Azure/GCP use one or more. | [optional] 
**propagate_to_private_offers** | **bool** | PropagateToPrivateOffers, when true, opts this AWS product reprice into propagating the new list price to the product&#39;s released private offers: after the product change set succeeds, each private offer carrying a stored discount is re-priced as listRate*(1-discount/100) (offers without a stored discount are skipped). AWS-only; default false (behaviour unchanged). Azure percentage / GCP offers track list price natively and need no propagation. | [optional] 
**skip_product_update** | **bool** | SkipProductUpdate, when true, leaves the product&#39;s list price untouched and only re-prices the USAGE DIMENSIONS of the product&#39;s released private offers, from the CURRENT stored list price and each offer&#39;s stored discount. Use it to re-apply discounts after they drifted (e.g. an offer was repriced outside Suger, or a discount was backfilled later) without submitting a product change set. Offers priced with committed/upfront terms are not re-priced. AWS-only, must be sent without Plans, and honoured only by the product update-pricing endpoint — the offer update-pricing endpoint shares this request type but ignores this field. | [optional] 

## Example

```python
from suger_sdk_python.models.update_product_price_request import UpdateProductPriceRequest

# TODO update the JSON string below
json = "{}"
# create an instance of UpdateProductPriceRequest from a JSON string
update_product_price_request_instance = UpdateProductPriceRequest.from_json(json)
# print the JSON string representation of the object
print(UpdateProductPriceRequest.to_json())

# convert the object into a dict
update_product_price_request_dict = update_product_price_request_instance.to_dict()
# create an instance of UpdateProductPriceRequest from a dict
update_product_price_request_from_dict = UpdateProductPriceRequest.from_dict(update_product_price_request_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


