# OrmWorkloadOfferSet


## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**buyer_ids** | **List[str]** | BuyerIds holds the value of the \&quot;buyer_ids\&quot; field. | [optional] 
**created_by** | **str** | CreatedBy holds the value of the \&quot;created_by\&quot; field. | [optional] 
**creation_time** | **datetime** | CreationTime holds the value of the \&quot;creation_time\&quot; field. | [optional] 
**expire_time** | **datetime** | ExpireTime holds the value of the \&quot;expire_time\&quot; field. | [optional] 
**external_id** | **str** | ExternalID holds the value of the \&quot;external_id\&quot; field. | [optional] 
**id** | **str** | ID of the ent. | [optional] 
**info** | [**OfferSetInfo**](OfferSetInfo.md) | Info holds the value of the \&quot;info\&quot; field. | [optional] 
**last_update_time** | **datetime** | LastUpdateTime holds the value of the \&quot;last_update_time\&quot; field. | [optional] 
**last_updated_by** | **str** | LastUpdatedBy holds the value of the \&quot;last_updated_by\&quot; field. | [optional] 
**meta_info** | [**WorkloadMetaInfo**](WorkloadMetaInfo.md) | MetaInfo holds the value of the \&quot;meta_info\&quot; field. | [optional] 
**name** | **str** | Name holds the value of the \&quot;name\&quot; field. | [optional] 
**offer_ids** | **List[str]** | OfferIds holds the value of the \&quot;offer_ids\&quot; field. | [optional] 
**organization_id** | **str** | OrganizationID holds the value of the \&quot;organization_id\&quot; field. | [optional] 
**partner** | **str** | Partner holds the value of the \&quot;partner\&quot; field. | [optional] 
**partner_id** | **str** | PartnerID holds the value of the \&quot;partner_id\&quot; field. | [optional] 
**service** | **str** | Service holds the value of the \&quot;service\&quot; field. | [optional] 
**status** | **str** | Status holds the value of the \&quot;status\&quot; field. | [optional] 

## Example

```python
from suger_sdk_python.models.orm_workload_offer_set import OrmWorkloadOfferSet

# TODO update the JSON string below
json = "{}"
# create an instance of OrmWorkloadOfferSet from a JSON string
orm_workload_offer_set_instance = OrmWorkloadOfferSet.from_json(json)
# print the JSON string representation of the object
print(OrmWorkloadOfferSet.to_json())

# convert the object into a dict
orm_workload_offer_set_dict = orm_workload_offer_set_instance.to_dict()
# create an instance of OrmWorkloadOfferSet from a dict
orm_workload_offer_set_from_dict = OrmWorkloadOfferSet.from_dict(orm_workload_offer_set_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


