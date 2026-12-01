# GcpPrivateOfferSkuDiscount


## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**discount** | [**GcpMarketplacePrivateOfferPriceModelDiscount**](GcpMarketplacePrivateOfferPriceModelDiscount.md) | Discount contains the discount percentage for this SKU. | [optional] 
**sku** | **str** | Sku is the full GCP SKU resource name. Format: projects/{project}/services/{service}/skus/{sku_id} Example: projects/389988413652/services/suger-test-product.endpoints.suger-private.cloud.goog/skus/6433-8887-7596 | [optional] 

## Example

```python
from suger_sdk_python.models.gcp_private_offer_sku_discount import GcpPrivateOfferSkuDiscount

# TODO update the JSON string below
json = "{}"
# create an instance of GcpPrivateOfferSkuDiscount from a JSON string
gcp_private_offer_sku_discount_instance = GcpPrivateOfferSkuDiscount.from_json(json)
# print the JSON string representation of the object
print(GcpPrivateOfferSkuDiscount.to_json())

# convert the object into a dict
gcp_private_offer_sku_discount_dict = gcp_private_offer_sku_discount_instance.to_dict()
# create an instance of GcpPrivateOfferSkuDiscount from a dict
gcp_private_offer_sku_discount_from_dict = GcpPrivateOfferSkuDiscount.from_dict(gcp_private_offer_sku_discount_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


