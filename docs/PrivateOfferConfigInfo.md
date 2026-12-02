# PrivateOfferConfigInfo


## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**auto_add_contact_tags** | **List[str]** | Product tags whose contacts a new direct private offer starts with: the contacts at the buyer&#39;s email domain carrying the tag, filed by hand or routed. | [optional] 
**dimension_tag_configs** | [**List[DimensionTagConfig]**](DimensionTagConfig.md) | Per-cloud tagging config heads (one per AWS/AZURE/GCP), mirroring the Salesforce/HubSpot config-head pattern. The tag rows live in the dimension_tag_set table, not here. | [optional] 
**enable_contact_routing** | **bool** | Fans a product&#39;s tag values onto its offers&#39; contacts as they are tagged or attached. Turning it off stops new fan-out; it never removes a value a contact already carries. | [optional] 
**enable_dimension_tagging** | **bool** | Enable Dimension Tagging &amp; Discount Groups for this org. Default false: when off, offer creation behaves exactly as today (flat per-dimension pricing) and the tagging UI is hidden. | [optional] 
**enable_list_product_filter** | **bool** | Enable the filter on the product listing API. Default is false. | [optional] 
**hubspot_field_mapping_config** | [**OfferFieldMappingConfigInfo**](OfferFieldMappingConfigInfo.md) | The config info for offer field mapping from a hubspot object | [optional] 
**list_product_filter_code** | **str** | The product filter code (Javascript) for the product listing API if enabled. It is executed in a secure JS sandbox environment to filter the products. | [optional] 
**product_default_offer_values** | [**Dict[str, ProductDefaultOfferValues]**](ProductDefaultOfferValues.md) | Per-product default offer values applied when creating a fresh GCP private offer. Keyed by product ID. Only GCP private offers are supported initially. Clone-offer values always win over these defaults; defaults only apply to truly-fresh offers. | [optional] 
**product_tag_configs** | [**List[ProductTagConfig]**](ProductTagConfig.md) | Per-cloud product-tagging config heads, mirroring DimensionTagConfigs. A cloud only shows on the settings page once its head exists; the tag values themselves live on the products. | [optional] 
**salesforce_field_mapping_config** | [**OfferFieldMappingConfigInfo**](OfferFieldMappingConfigInfo.md) | The config info for offer field mapping from a Salesforce object | [optional] 

## Example

```python
from suger_sdk_python.models.private_offer_config_info import PrivateOfferConfigInfo

# TODO update the JSON string below
json = "{}"
# create an instance of PrivateOfferConfigInfo from a JSON string
private_offer_config_info_instance = PrivateOfferConfigInfo.from_json(json)
# print the JSON string representation of the object
print(PrivateOfferConfigInfo.to_json())

# convert the object into a dict
private_offer_config_info_dict = private_offer_config_info_instance.to_dict()
# create an instance of PrivateOfferConfigInfo from a dict
private_offer_config_info_from_dict = PrivateOfferConfigInfo.from_dict(private_offer_config_info_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


