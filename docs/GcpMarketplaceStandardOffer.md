# GcpMarketplaceStandardOffer


## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**effective_time** | **datetime** |  | [optional] 
**expire_time** | **datetime** |  | [optional] 
**name** | **str** |  | [optional] 
**service_level** | **str** |  | [optional] 
**title** | **str** |  | [optional] 

## Example

```python
from suger_sdk_python.models.gcp_marketplace_standard_offer import GcpMarketplaceStandardOffer

# TODO update the JSON string below
json = "{}"
# create an instance of GcpMarketplaceStandardOffer from a JSON string
gcp_marketplace_standard_offer_instance = GcpMarketplaceStandardOffer.from_json(json)
# print the JSON string representation of the object
print(GcpMarketplaceStandardOffer.to_json())

# convert the object into a dict
gcp_marketplace_standard_offer_dict = gcp_marketplace_standard_offer_instance.to_dict()
# create an instance of GcpMarketplaceStandardOffer from a dict
gcp_marketplace_standard_offer_from_dict = GcpMarketplaceStandardOffer.from_dict(gcp_marketplace_standard_offer_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


