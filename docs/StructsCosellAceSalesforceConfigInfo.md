# StructsCosellAceSalesforceConfigInfo


## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**account_address_sync_mode** | **str** |  | [optional] 
**account_address_type** | **str** | shipping or billing | [optional] 
**account_record_type** | **str** | options for \&quot;Customer Company\&quot; | [optional] 
**ace_default_industry** | **str** |  | [optional] 
**ace_default_industry_other** | **str** |  | [optional] 
**auto_share_conditions** | **str** |  | [optional] 
**auto_share_enabled** | **bool** | options for AutoShare | [optional] 
**cloud_partner_default_values** | **Dict[str, object]** |  | [optional] 
**contact_record_type** | **str** | options for \&quot;Customer End User Contact\&quot; | [optional] 
**contact_role** | **str** |  | [optional] 
**contact_sync_mode** | **str** |  | [optional] 
**crm_partner_default_values** | **Dict[str, object]** | Default values. They take precedence over field mappings. | [optional] 
**customer_contact_sharing_enabled** | **bool** | options for sharing contacts outbound | [optional] 
**enabled** | **bool** | Overall switch - nothing will be applied if not enabled. | [optional] 
**expected_monthly_aws_revenue_factor** | **float** | options for expectedMonthlyAwsRevenue Whatever field mapped to &#x60;expectedMonthlyAwsRevenue&#x60;, apply this factor on that field to auto-calculate the value. | [optional] 
**field_mappings** | [**List[StructsCosellFieldMapping]**](StructsCosellFieldMapping.md) |  | [optional] 
**hashtags** | **List[str]** | options for applying hashtags in the project title | [optional] 
**isv_primary_contact_sharing_enabled** | **bool** |  | [optional] 
**opportunity_record_type** | **str** |  | [optional] 
**set_customer_contact_as_primary** | **bool** |  | [optional] 

## Example

```python
from suger_sdk_python.models.structs_cosell_ace_salesforce_config_info import StructsCosellAceSalesforceConfigInfo

# TODO update the JSON string below
json = "{}"
# create an instance of StructsCosellAceSalesforceConfigInfo from a JSON string
structs_cosell_ace_salesforce_config_info_instance = StructsCosellAceSalesforceConfigInfo.from_json(json)
# print the JSON string representation of the object
print(StructsCosellAceSalesforceConfigInfo.to_json())

# convert the object into a dict
structs_cosell_ace_salesforce_config_info_dict = structs_cosell_ace_salesforce_config_info_instance.to_dict()
# create an instance of StructsCosellAceSalesforceConfigInfo from a dict
structs_cosell_ace_salesforce_config_info_from_dict = StructsCosellAceSalesforceConfigInfo.from_dict(structs_cosell_ace_salesforce_config_info_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


