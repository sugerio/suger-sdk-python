# StructsCosellMicrosoftHubspotConfigInfo


## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**cloud_partner_default_values** | **Dict[str, object]** |  | [optional] 
**crm_partner_default_values** | **Dict[str, object]** | Default values | [optional] 
**field_mappings** | [**List[StructsCosellFieldMapping]**](StructsCosellFieldMapping.md) |  | [optional] 
**outbound_stage_mapping** | **Dict[str, str]** | Outbound Stage Mapping | [optional] 
**share_contact** | **bool** | Options for sharing contacts/owners outbound | [optional] 
**share_owner** | **bool** |  | [optional] 

## Example

```python
from suger_sdk_python.models.structs_cosell_microsoft_hubspot_config_info import StructsCosellMicrosoftHubspotConfigInfo

# TODO update the JSON string below
json = "{}"
# create an instance of StructsCosellMicrosoftHubspotConfigInfo from a JSON string
structs_cosell_microsoft_hubspot_config_info_instance = StructsCosellMicrosoftHubspotConfigInfo.from_json(json)
# print the JSON string representation of the object
print(StructsCosellMicrosoftHubspotConfigInfo.to_json())

# convert the object into a dict
structs_cosell_microsoft_hubspot_config_info_dict = structs_cosell_microsoft_hubspot_config_info_instance.to_dict()
# create an instance of StructsCosellMicrosoftHubspotConfigInfo from a dict
structs_cosell_microsoft_hubspot_config_info_from_dict = StructsCosellMicrosoftHubspotConfigInfo.from_dict(structs_cosell_microsoft_hubspot_config_info_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


