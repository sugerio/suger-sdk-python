# StructsFundingApplicationFieldMappingPreviewRequest


## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**context_key** | [**StructsFundingApplicationFieldMappingPreviewContextKey**](StructsFundingApplicationFieldMappingPreviewContextKey.md) |  | [optional] 
**crm_opportunity_id** | **str** |  | [optional] 

## Example

```python
from suger_sdk_python.models.structs_funding_application_field_mapping_preview_request import StructsFundingApplicationFieldMappingPreviewRequest

# TODO update the JSON string below
json = "{}"
# create an instance of StructsFundingApplicationFieldMappingPreviewRequest from a JSON string
structs_funding_application_field_mapping_preview_request_instance = StructsFundingApplicationFieldMappingPreviewRequest.from_json(json)
# print the JSON string representation of the object
print(StructsFundingApplicationFieldMappingPreviewRequest.to_json())

# convert the object into a dict
structs_funding_application_field_mapping_preview_request_dict = structs_funding_application_field_mapping_preview_request_instance.to_dict()
# create an instance of StructsFundingApplicationFieldMappingPreviewRequest from a dict
structs_funding_application_field_mapping_preview_request_from_dict = StructsFundingApplicationFieldMappingPreviewRequest.from_dict(structs_funding_application_field_mapping_preview_request_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


