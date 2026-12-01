# StructsFundingApplicationFieldMappingConfigInfo


## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**cloud_partner** | [**Partner**](Partner.md) |  | [optional] 
**crm_partner** | [**Partner**](Partner.md) |  | [optional] 
**funding_type** | **str** |  | [optional] 
**last_modify_time** | **datetime** |  | [optional] 
**mapping_info** | [**StructsFundingApplicationFieldMappingInfo**](StructsFundingApplicationFieldMappingInfo.md) |  | [optional] 
**program_type** | **str** |  | [optional] 

## Example

```python
from suger_sdk_python.models.structs_funding_application_field_mapping_config_info import StructsFundingApplicationFieldMappingConfigInfo

# TODO update the JSON string below
json = "{}"
# create an instance of StructsFundingApplicationFieldMappingConfigInfo from a JSON string
structs_funding_application_field_mapping_config_info_instance = StructsFundingApplicationFieldMappingConfigInfo.from_json(json)
# print the JSON string representation of the object
print(StructsFundingApplicationFieldMappingConfigInfo.to_json())

# convert the object into a dict
structs_funding_application_field_mapping_config_info_dict = structs_funding_application_field_mapping_config_info_instance.to_dict()
# create an instance of StructsFundingApplicationFieldMappingConfigInfo from a dict
structs_funding_application_field_mapping_config_info_from_dict = StructsFundingApplicationFieldMappingConfigInfo.from_dict(structs_funding_application_field_mapping_config_info_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


