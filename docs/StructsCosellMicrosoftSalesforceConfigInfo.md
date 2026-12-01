# StructsCosellMicrosoftSalesforceConfigInfo


## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**account_address_type** | **str** | Use shipping or billing | [optional] 
**cloud_partner_default_values** | **Dict[str, object]** |  | [optional] 
**crm_partner_default_values** | **Dict[str, object]** | Default values | [optional] 
**enable_sales_stage_sync** | **bool** | Enable Sales Stage Sync | [optional] 
**field_mappings** | [**List[StructsCosellFieldMapping]**](StructsCosellFieldMapping.md) |  | [optional] 
**outbound_stage_mapping** | **Dict[str, str]** | Outbound Stage Mapping | [optional] 
**share_contact** | **bool** | Options for sharing contacts/owners outbound | [optional] 
**share_owner** | **bool** |  | [optional] 

## Example

```python
from suger_sdk_python.models.structs_cosell_microsoft_salesforce_config_info import StructsCosellMicrosoftSalesforceConfigInfo

# TODO update the JSON string below
json = "{}"
# create an instance of StructsCosellMicrosoftSalesforceConfigInfo from a JSON string
structs_cosell_microsoft_salesforce_config_info_instance = StructsCosellMicrosoftSalesforceConfigInfo.from_json(json)
# print the JSON string representation of the object
print(StructsCosellMicrosoftSalesforceConfigInfo.to_json())

# convert the object into a dict
structs_cosell_microsoft_salesforce_config_info_dict = structs_cosell_microsoft_salesforce_config_info_instance.to_dict()
# create an instance of StructsCosellMicrosoftSalesforceConfigInfo from a dict
structs_cosell_microsoft_salesforce_config_info_from_dict = StructsCosellMicrosoftSalesforceConfigInfo.from_dict(structs_cosell_microsoft_salesforce_config_info_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


