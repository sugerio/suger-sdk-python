# GcpMarketplacePrivateOfferPriceModelOverage


## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**discount** | [**GcpMarketplacePrivateOfferPriceModelDiscount**](GcpMarketplacePrivateOfferPriceModelDiscount.md) |  | [optional] 
**sku_discounts** | [**List[GcpPrivateOfferSkuDiscount]**](GcpPrivateOfferSkuDiscount.md) |  | [optional] 

## Example

```python
from suger_sdk_python.models.gcp_marketplace_private_offer_price_model_overage import GcpMarketplacePrivateOfferPriceModelOverage

# TODO update the JSON string below
json = "{}"
# create an instance of GcpMarketplacePrivateOfferPriceModelOverage from a JSON string
gcp_marketplace_private_offer_price_model_overage_instance = GcpMarketplacePrivateOfferPriceModelOverage.from_json(json)
# print the JSON string representation of the object
print(GcpMarketplacePrivateOfferPriceModelOverage.to_json())

# convert the object into a dict
gcp_marketplace_private_offer_price_model_overage_dict = gcp_marketplace_private_offer_price_model_overage_instance.to_dict()
# create an instance of GcpMarketplacePrivateOfferPriceModelOverage from a dict
gcp_marketplace_private_offer_price_model_overage_from_dict = GcpMarketplacePrivateOfferPriceModelOverage.from_dict(gcp_marketplace_private_offer_price_model_overage_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


