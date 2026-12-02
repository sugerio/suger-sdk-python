# CreateOfferSetParams


## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**buyer_ids** | **List[str]** |  | [optional] 
**created_by** | **str** |  | [optional] 
**creation_time** | **datetime** | Optional | [optional] 
**expire_time** | **datetime** | Optional | [optional] 
**external_id** | **str** | Leave it empty when creating offer set. | [optional] 
**id** | **str** | Leave it empty when creating offer set. | [optional] 
**info** | [**OfferSetInfo**](OfferSetInfo.md) |  | 
**last_updated_by** | **str** |  | [optional] 
**meta_info** | [**WorkloadMetaInfo**](WorkloadMetaInfo.md) |  | [optional] 
**name** | **str** | OfferSet name | 
**offers** | [**List[WorkloadOffer]**](WorkloadOffer.md) |  | [optional] 
**organization_id** | **str** |  | 
**partner** | [**Partner**](Partner.md) |  | [optional] 
**partner_id** | **str** |  | [optional] 
**service** | [**PartnerService**](PartnerService.md) |  | [optional] 
**status** | [**OfferSetStatus**](OfferSetStatus.md) |  | [optional] 

## Example

```python
from suger_sdk_python.models.create_offer_set_params import CreateOfferSetParams

# TODO update the JSON string below
json = "{}"
# create an instance of CreateOfferSetParams from a JSON string
create_offer_set_params_instance = CreateOfferSetParams.from_json(json)
# print the JSON string representation of the object
print(CreateOfferSetParams.to_json())

# convert the object into a dict
create_offer_set_params_dict = create_offer_set_params_instance.to_dict()
# create an instance of CreateOfferSetParams from a dict
create_offer_set_params_from_dict = CreateOfferSetParams.from_dict(create_offer_set_params_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


