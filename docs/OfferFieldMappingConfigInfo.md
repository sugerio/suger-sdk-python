# OfferFieldMappingConfigInfo


## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**aws_fillers** | **List[Dict[str, object]]** | All field mapping rules for each AWS Offer field. | [optional] 
**azure_fillers** | **List[Dict[str, object]]** | All field mapping rules for each Azure Offer field. | [optional] 
**gcp_fillers** | **List[Dict[str, object]]** | All field mapping rules for each GCP Offer field. | [optional] 
**partner_select_expression** | **str** | For some customers, it’s necessary to select the target cloud partner based on the data from the source Salesforce object. For example, if the Opportunity object has a field named Marketplace__c, we can use the expression {{ .Marketplace__c }} to evaluate its value and determine the target cloud partner. If Marketplace__c is set to &#x60;AWS&#x60;, the opportunity will be mapped to an AWS Offer, The evaluated result is expected to be one of AWS, Azure, or GCP. | [optional] 
**source_object_type** | **str** | The type of source CRM object, usually an Opportunity or an CPQ Quote in Salesforce In Hubspot, it is always a Deal object for now | [optional] 

## Example

```python
from suger_sdk_python.models.offer_field_mapping_config_info import OfferFieldMappingConfigInfo

# TODO update the JSON string below
json = "{}"
# create an instance of OfferFieldMappingConfigInfo from a JSON string
offer_field_mapping_config_info_instance = OfferFieldMappingConfigInfo.from_json(json)
# print the JSON string representation of the object
print(OfferFieldMappingConfigInfo.to_json())

# convert the object into a dict
offer_field_mapping_config_info_dict = offer_field_mapping_config_info_instance.to_dict()
# create an instance of OfferFieldMappingConfigInfo from a dict
offer_field_mapping_config_info_from_dict = OfferFieldMappingConfigInfo.from_dict(offer_field_mapping_config_info_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


