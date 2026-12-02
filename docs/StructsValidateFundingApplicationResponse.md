# StructsValidateFundingApplicationResponse


## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**errors** | [**List[StructsFundingApplicationFieldMappingIssue]**](StructsFundingApplicationFieldMappingIssue.md) |  | [optional] 

## Example

```python
from suger_sdk_python.models.structs_validate_funding_application_response import StructsValidateFundingApplicationResponse

# TODO update the JSON string below
json = "{}"
# create an instance of StructsValidateFundingApplicationResponse from a JSON string
structs_validate_funding_application_response_instance = StructsValidateFundingApplicationResponse.from_json(json)
# print the JSON string representation of the object
print(StructsValidateFundingApplicationResponse.to_json())

# convert the object into a dict
structs_validate_funding_application_response_dict = structs_validate_funding_application_response_instance.to_dict()
# create an instance of StructsValidateFundingApplicationResponse from a dict
structs_validate_funding_application_response_from_dict = StructsValidateFundingApplicationResponse.from_dict(structs_validate_funding_application_response_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


