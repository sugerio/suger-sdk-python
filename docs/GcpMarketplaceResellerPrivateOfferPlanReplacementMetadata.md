# GcpMarketplaceResellerPrivateOfferPlanReplacementMetadata


## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**coterm_alignment** | **str** |  | [optional] 
**replaced_reseller_private_offer_plan** | **str** | In format of \&quot;resellerPrivateOfferPlans/{resellerPrivateOfferPlanId}\&quot;. | [optional] 

## Example

```python
from suger_sdk_python.models.gcp_marketplace_reseller_private_offer_plan_replacement_metadata import GcpMarketplaceResellerPrivateOfferPlanReplacementMetadata

# TODO update the JSON string below
json = "{}"
# create an instance of GcpMarketplaceResellerPrivateOfferPlanReplacementMetadata from a JSON string
gcp_marketplace_reseller_private_offer_plan_replacement_metadata_instance = GcpMarketplaceResellerPrivateOfferPlanReplacementMetadata.from_json(json)
# print the JSON string representation of the object
print(GcpMarketplaceResellerPrivateOfferPlanReplacementMetadata.to_json())

# convert the object into a dict
gcp_marketplace_reseller_private_offer_plan_replacement_metadata_dict = gcp_marketplace_reseller_private_offer_plan_replacement_metadata_instance.to_dict()
# create an instance of GcpMarketplaceResellerPrivateOfferPlanReplacementMetadata from a dict
gcp_marketplace_reseller_private_offer_plan_replacement_metadata_from_dict = GcpMarketplaceResellerPrivateOfferPlanReplacementMetadata.from_dict(gcp_marketplace_reseller_private_offer_plan_replacement_metadata_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


