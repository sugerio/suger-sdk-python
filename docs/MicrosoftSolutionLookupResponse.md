# MicrosoftSolutionLookupResponse


## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**odata_context** | **str** |  | [optional] 
**odata_count** | **int** |  | [optional] 
**value** | [**List[MicrosoftSolution]**](MicrosoftSolution.md) |  | [optional] 

## Example

```python
from suger_sdk_python.models.microsoft_solution_lookup_response import MicrosoftSolutionLookupResponse

# TODO update the JSON string below
json = "{}"
# create an instance of MicrosoftSolutionLookupResponse from a JSON string
microsoft_solution_lookup_response_instance = MicrosoftSolutionLookupResponse.from_json(json)
# print the JSON string representation of the object
print(MicrosoftSolutionLookupResponse.to_json())

# convert the object into a dict
microsoft_solution_lookup_response_dict = microsoft_solution_lookup_response_instance.to_dict()
# create an instance of MicrosoftSolutionLookupResponse from a dict
microsoft_solution_lookup_response_from_dict = MicrosoftSolutionLookupResponse.from_dict(microsoft_solution_lookup_response_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


