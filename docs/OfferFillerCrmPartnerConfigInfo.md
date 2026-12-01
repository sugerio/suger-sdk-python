# OfferFillerCrmPartnerConfigInfo


## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**eula_lookup_field** | **str** | EulaLookupField is one direct, single-target Salesforce reference field on SourceObjectType. | [optional] 
**offer_filler_selection_config** | **List[Dict[str, object]]** |  | [optional] 
**source_object_type** | **str** |  | [optional] 

## Example

```python
from suger_sdk_python.models.offer_filler_crm_partner_config_info import OfferFillerCrmPartnerConfigInfo

# TODO update the JSON string below
json = "{}"
# create an instance of OfferFillerCrmPartnerConfigInfo from a JSON string
offer_filler_crm_partner_config_info_instance = OfferFillerCrmPartnerConfigInfo.from_json(json)
# print the JSON string representation of the object
print(OfferFillerCrmPartnerConfigInfo.to_json())

# convert the object into a dict
offer_filler_crm_partner_config_info_dict = offer_filler_crm_partner_config_info_instance.to_dict()
# create an instance of OfferFillerCrmPartnerConfigInfo from a dict
offer_filler_crm_partner_config_info_from_dict = OfferFillerCrmPartnerConfigInfo.from_dict(offer_filler_crm_partner_config_info_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


