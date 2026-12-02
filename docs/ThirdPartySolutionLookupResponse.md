# ThirdPartySolutionLookupResponse


## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**odata_context** | **str** |  | [optional] 
**odata_count** | **int** |  | [optional] 
**value** | [**List[ThirdPartySolution]**](ThirdPartySolution.md) |  | [optional] 

## Example

```python
from suger_sdk_python.models.third_party_solution_lookup_response import ThirdPartySolutionLookupResponse

# TODO update the JSON string below
json = "{}"
# create an instance of ThirdPartySolutionLookupResponse from a JSON string
third_party_solution_lookup_response_instance = ThirdPartySolutionLookupResponse.from_json(json)
# print the JSON string representation of the object
print(ThirdPartySolutionLookupResponse.to_json())

# convert the object into a dict
third_party_solution_lookup_response_dict = third_party_solution_lookup_response_instance.to_dict()
# create an instance of ThirdPartySolutionLookupResponse from a dict
third_party_solution_lookup_response_from_dict = ThirdPartySolutionLookupResponse.from_dict(third_party_solution_lookup_response_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


