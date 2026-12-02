# StructsValidateFundingApplicationRequest


## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**context_key** | [**StructsFundingApplicationFieldMappingPreviewContextKey**](StructsFundingApplicationFieldMappingPreviewContextKey.md) |  | [optional] 
**funding_application** | **Dict[str, object]** |  | [optional] 

## Example

```python
from suger_sdk_python.models.structs_validate_funding_application_request import StructsValidateFundingApplicationRequest

# TODO update the JSON string below
json = "{}"
# create an instance of StructsValidateFundingApplicationRequest from a JSON string
structs_validate_funding_application_request_instance = StructsValidateFundingApplicationRequest.from_json(json)
# print the JSON string representation of the object
print(StructsValidateFundingApplicationRequest.to_json())

# convert the object into a dict
structs_validate_funding_application_request_dict = structs_validate_funding_application_request_instance.to_dict()
# create an instance of StructsValidateFundingApplicationRequest from a dict
structs_validate_funding_application_request_from_dict = StructsValidateFundingApplicationRequest.from_dict(structs_validate_funding_application_request_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


