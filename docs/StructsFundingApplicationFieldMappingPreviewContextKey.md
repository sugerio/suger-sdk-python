# StructsFundingApplicationFieldMappingPreviewContextKey


## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**cloud_partner** | [**Partner**](Partner.md) |  | [optional] 
**crm_partner** | [**Partner**](Partner.md) |  | [optional] 
**funding_type** | **str** |  | [optional] 
**program_type** | **str** |  | [optional] 

## Example

```python
from suger_sdk_python.models.structs_funding_application_field_mapping_preview_context_key import StructsFundingApplicationFieldMappingPreviewContextKey

# TODO update the JSON string below
json = "{}"
# create an instance of StructsFundingApplicationFieldMappingPreviewContextKey from a JSON string
structs_funding_application_field_mapping_preview_context_key_instance = StructsFundingApplicationFieldMappingPreviewContextKey.from_json(json)
# print the JSON string representation of the object
print(StructsFundingApplicationFieldMappingPreviewContextKey.to_json())

# convert the object into a dict
structs_funding_application_field_mapping_preview_context_key_dict = structs_funding_application_field_mapping_preview_context_key_instance.to_dict()
# create an instance of StructsFundingApplicationFieldMappingPreviewContextKey from a dict
structs_funding_application_field_mapping_preview_context_key_from_dict = StructsFundingApplicationFieldMappingPreviewContextKey.from_dict(structs_funding_application_field_mapping_preview_context_key_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


