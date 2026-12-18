# StructsCosellFieldMapping


## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**cloud_partner_default_value** | **object** | Not read by the server. | [optional] 
**cloud_partner_field** | **str** |  | [optional] 
**crm_partner_default_value** | **object** |  | [optional] 
**crm_partner_field** | **str** |  | [optional] 
**picklist_map** | **Dict[str, str]** |  | [optional] 
**picklist_map_reversed** | **Dict[str, str]** |  | [optional] 
**sync_mode** | **str** |  | [optional] 

## Example

```python
from suger_sdk_python.models.structs_cosell_field_mapping import StructsCosellFieldMapping

# TODO update the JSON string below
json = "{}"
# create an instance of StructsCosellFieldMapping from a JSON string
structs_cosell_field_mapping_instance = StructsCosellFieldMapping.from_json(json)
# print the JSON string representation of the object
print(StructsCosellFieldMapping.to_json())

# convert the object into a dict
structs_cosell_field_mapping_dict = structs_cosell_field_mapping_instance.to_dict()
# create an instance of StructsCosellFieldMapping from a dict
structs_cosell_field_mapping_from_dict = StructsCosellFieldMapping.from_dict(structs_cosell_field_mapping_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


