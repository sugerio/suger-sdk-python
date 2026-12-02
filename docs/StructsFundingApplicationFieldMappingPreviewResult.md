# StructsFundingApplicationFieldMappingPreviewResult


## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**crm_opportunity_id** | **str** |  | [optional] 
**funding_application** | **Dict[str, object]** |  | [optional] 
**mapping_errors** | [**List[StructsFundingApplicationFieldMappingIssue]**](StructsFundingApplicationFieldMappingIssue.md) |  | [optional] 
**success** | **bool** |  | [optional] 
**warnings** | [**List[StructsFundingApplicationFieldMappingIssue]**](StructsFundingApplicationFieldMappingIssue.md) |  | [optional] 

## Example

```python
from suger_sdk_python.models.structs_funding_application_field_mapping_preview_result import StructsFundingApplicationFieldMappingPreviewResult

# TODO update the JSON string below
json = "{}"
# create an instance of StructsFundingApplicationFieldMappingPreviewResult from a JSON string
structs_funding_application_field_mapping_preview_result_instance = StructsFundingApplicationFieldMappingPreviewResult.from_json(json)
# print the JSON string representation of the object
print(StructsFundingApplicationFieldMappingPreviewResult.to_json())

# convert the object into a dict
structs_funding_application_field_mapping_preview_result_dict = structs_funding_application_field_mapping_preview_result_instance.to_dict()
# create an instance of StructsFundingApplicationFieldMappingPreviewResult from a dict
structs_funding_application_field_mapping_preview_result_from_dict = StructsFundingApplicationFieldMappingPreviewResult.from_dict(structs_funding_application_field_mapping_preview_result_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


