# FundingApplicationDraftResponse


## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**errors** | [**List[StructsFundingApplicationFieldMappingIssue]**](StructsFundingApplicationFieldMappingIssue.md) | Errors lists what AWS Partner Central would reject today, one entry per field; empty when the draft is ready to submit. | [optional] 
**funding_application** | [**OrmFundingApplication**](OrmFundingApplication.md) |  | [optional] 

## Example

```python
from suger_sdk_python.models.funding_application_draft_response import FundingApplicationDraftResponse

# TODO update the JSON string below
json = "{}"
# create an instance of FundingApplicationDraftResponse from a JSON string
funding_application_draft_response_instance = FundingApplicationDraftResponse.from_json(json)
# print the JSON string representation of the object
print(FundingApplicationDraftResponse.to_json())

# convert the object into a dict
funding_application_draft_response_dict = funding_application_draft_response_instance.to_dict()
# create an instance of FundingApplicationDraftResponse from a dict
funding_application_draft_response_from_dict = FundingApplicationDraftResponse.from_dict(funding_application_draft_response_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


