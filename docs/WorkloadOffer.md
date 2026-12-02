# WorkloadOffer


## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**buyer_id** | **str** |  | [optional] 
**channel_type** | [**ChannelType**](ChannelType.md) |  | [optional] 
**contact_ids** | **List[str]** |  | [optional] 
**created_by** | **str** |  | [optional] 
**creation_time** | **datetime** |  | [optional] 
**end_time** | **datetime** | nullable | [optional] 
**expire_time** | **datetime** | nullable | [optional] 
**external_id** | **str** |  | [optional] 
**external_status** | **str** | ExternalStatus is the raw status/state AWS reports on the offer entity (e.g. \&quot;Draft\&quot;, \&quot;Released\&quot;), stored verbatim -- distinct from Status, which Suger derives for its own business logic. Mirrors WorkloadEntitlement.ExternalStatus. | [optional] 
**id** | **str** |  | [optional] 
**info** | [**OfferInfo**](OfferInfo.md) |  | [optional] 
**last_update_time** | **datetime** |  | [optional] 
**last_updated_by** | **str** |  | [optional] 
**meta_info** | [**WorkloadMetaInfo**](WorkloadMetaInfo.md) |  | [optional] 
**name** | **str** |  | [optional] 
**offer_type** | [**OfferType**](OfferType.md) |  | [optional] 
**organization_id** | **str** |  | [optional] 
**partner** | [**Partner**](Partner.md) |  | [optional] 
**partner_id** | **str** |  | [optional] 
**pricing_type** | [**PricingType**](PricingType.md) |  | [optional] 
**product_id** | **str** |  | [optional] 
**product_type** | [**ProductType**](ProductType.md) |  | [optional] 
**service** | [**PartnerService**](PartnerService.md) |  | [optional] 
**status** | [**OfferStatus**](OfferStatus.md) |  | [optional] 
**sub_status** | [**OfferSubStatus**](OfferSubStatus.md) |  | [optional] 

## Example

```python
from suger_sdk_python.models.workload_offer import WorkloadOffer

# TODO update the JSON string below
json = "{}"
# create an instance of WorkloadOffer from a JSON string
workload_offer_instance = WorkloadOffer.from_json(json)
# print the JSON string representation of the object
print(WorkloadOffer.to_json())

# convert the object into a dict
workload_offer_dict = workload_offer_instance.to_dict()
# create an instance of WorkloadOffer from a dict
workload_offer_from_dict = WorkloadOffer.from_dict(workload_offer_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


