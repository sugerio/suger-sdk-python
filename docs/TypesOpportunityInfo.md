# TypesOpportunityInfo


## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**confidential** | **bool** | Confidential is a flag to mark if the Opportunity is confidential. Optional | [optional] 
**description** | **str** | optional; Opportunity description | [optional] 
**display_name** | **str** | DisplayName is the display name for the Opportunity. Optional; Default name is {customerName}-{productCategory} | [optional] 
**gcp_watermark** | **float** | GcpWatermark is a watermark value in the GCP system. Output only. | [optional] 
**indirect_partner_entity** | **str** | IndirectPartnerEntity is the ID of the Indirect Reseller for 2-tier deals. Optional; Format: partners/{id} | [optional] 
**opportunity_amount** | [**TypesGCPMoney**](TypesGCPMoney.md) | OpportunityAmount is the total estimated value of the Opportunity. Output only. | [optional] 
**partner_entity** | **str** | PartnerEntity is the ID of the Partner sourcing the deal. Required; format: partners/{id} | [optional] 
**product_category** | **List[str]** | Product Category for the Opportunity belongs to. For MVP, only 1 Product Category is supported. Cannot be edited after the Opportunity is Approved. Required | [optional] 
**product_family** | **List[str]** | Product Family the Opportunity belongs to. Derived from the Product Category. For MVP, only 1 Product Family is supported. Output only | [optional] 

## Example

```python
from suger_sdk_python.models.types_opportunity_info import TypesOpportunityInfo

# TODO update the JSON string below
json = "{}"
# create an instance of TypesOpportunityInfo from a JSON string
types_opportunity_info_instance = TypesOpportunityInfo.from_json(json)
# print the JSON string representation of the object
print(TypesOpportunityInfo.to_json())

# convert the object into a dict
types_opportunity_info_dict = types_opportunity_info_instance.to_dict()
# create an instance of TypesOpportunityInfo from a dict
types_opportunity_info_from_dict = TypesOpportunityInfo.from_dict(types_opportunity_info_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


