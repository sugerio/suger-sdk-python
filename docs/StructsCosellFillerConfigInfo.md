# StructsCosellFillerConfigInfo


## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**var_from** | [**Partner**](Partner.md) | From specifies the source partner system from which data originates | [optional] 
**last_modify_time** | **datetime** | LastModifyTime is the last modify time of the from-to configuration. | [optional] 
**mapping_info** | [**StructsCosellFillerFieldMappingInfo**](StructsCosellFillerFieldMappingInfo.md) | MappingInfo contains the detailed field mappings, sync rules, and automation settings that control how data is transformed between the partner systems | [optional] 
**to** | [**Partner**](Partner.md) | To specifies the destination partner system to which data will be synchronized | [optional] 
**version** | **str** | Version indicates the configuration schema version for backward compatibility. The default value is an empty string. | [optional] 

## Example

```python
from suger_sdk_python.models.structs_cosell_filler_config_info import StructsCosellFillerConfigInfo

# TODO update the JSON string below
json = "{}"
# create an instance of StructsCosellFillerConfigInfo from a JSON string
structs_cosell_filler_config_info_instance = StructsCosellFillerConfigInfo.from_json(json)
# print the JSON string representation of the object
print(StructsCosellFillerConfigInfo.to_json())

# convert the object into a dict
structs_cosell_filler_config_info_dict = structs_cosell_filler_config_info_instance.to_dict()
# create an instance of StructsCosellFillerConfigInfo from a dict
structs_cosell_filler_config_info_from_dict = StructsCosellFillerConfigInfo.from_dict(structs_cosell_filler_config_info_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


