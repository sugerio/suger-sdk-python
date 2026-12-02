# GcpOfferSkuDiscount


## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**discount** | **float** | Discount is the discount percentage for this metric (0-100). Example: 15 means 15% discount. | [optional] 
**metric_id** | **str** | MetricID is the usage metric identifier from the plan&#39;s usageFees. This must match a MetricID from the selected plan&#39;s PriceInfo.UsageFees. used for offer creation. Example: \&quot;offer_count\&quot;, \&quot;cosell_count\&quot;, \&quot;listing_count\&quot; | [optional] 
**sku_id** | **str** | SkuID comes from GCP marketplace,  Example:  \&quot;6433-8887-7596\&quot;, used for display only. | [optional] 

## Example

```python
from suger_sdk_python.models.gcp_offer_sku_discount import GcpOfferSkuDiscount

# TODO update the JSON string below
json = "{}"
# create an instance of GcpOfferSkuDiscount from a JSON string
gcp_offer_sku_discount_instance = GcpOfferSkuDiscount.from_json(json)
# print the JSON string representation of the object
print(GcpOfferSkuDiscount.to_json())

# convert the object into a dict
gcp_offer_sku_discount_dict = gcp_offer_sku_discount_instance.to_dict()
# create an instance of GcpOfferSkuDiscount from a dict
gcp_offer_sku_discount_from_dict = GcpOfferSkuDiscount.from_dict(gcp_offer_sku_discount_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


