# StructsCosellAceHubspotConfigInfo


## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**auto_share_enabled** | **bool** | options for AutoShare | [optional] 
**auto_share_hubspot_lists** | [**List[HubspotList]**](HubspotList.md) |  | [optional] 
**check_to_launch_field** | **str** |  | [optional] 
**cloud_partner_default_values** | **Dict[str, object]** |  | [optional] 
**company_association_type** | **int** | Other options | [optional] 
**company_sync_mode** | **str** |  | [optional] 
**contact_association_type** | **int** |  | [optional] 
**contact_sync_mode** | **str** |  | [optional] 
**crm_partner_default_values** | **Dict[str, object]** |  | [optional] 
**deal_pipeline_id_to_stage_mapping** | [**Dict[str, StructsBiStrMap]**](StructsBiStrMap.md) | Key: Deal pipeline ID. Value: Bi-directional map between AWS stage and deal stage. No need to store default stage for contacts and companies. We can use the CRMPartnerDefaultValue to store that. | [optional] 
**expected_monthly_aws_revenue_factor** | **float** | options for expectedMonthlyAwsRevenue Whatever field mapped to &#x60;expectedMonthlyAwsRevenue&#x60;, apply this factor on that field to auto-calculate the value. | [optional] 
**field_mappings** | [**List[StructsCosellFieldMapping]**](StructsCosellFieldMapping.md) |  | [optional] 
**object_type_to_default_pipeline_id** | **Dict[str, str]** | Key: Object Type (deals, companies, contacts). Value: Default pipeline ID to use when accepting inbound referrals. | [optional] 

## Example

```python
from suger_sdk_python.models.structs_cosell_ace_hubspot_config_info import StructsCosellAceHubspotConfigInfo

# TODO update the JSON string below
json = "{}"
# create an instance of StructsCosellAceHubspotConfigInfo from a JSON string
structs_cosell_ace_hubspot_config_info_instance = StructsCosellAceHubspotConfigInfo.from_json(json)
# print the JSON string representation of the object
print(StructsCosellAceHubspotConfigInfo.to_json())

# convert the object into a dict
structs_cosell_ace_hubspot_config_info_dict = structs_cosell_ace_hubspot_config_info_instance.to_dict()
# create an instance of StructsCosellAceHubspotConfigInfo from a dict
structs_cosell_ace_hubspot_config_info_from_dict = StructsCosellAceHubspotConfigInfo.from_dict(structs_cosell_ace_hubspot_config_info_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


