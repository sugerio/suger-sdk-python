# MicrosoftSolution


## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**identifiers** | [**List[MicrosoftSolutionIdentifier]**](MicrosoftSolutionIdentifier.md) |  | [optional] 
**incentives** | **List[object]** |  | [optional] 
**name** | **str** |  | [optional] 
**price_list_id** | **str** |  | [optional] 
**publisher_name** | **str** |  | [optional] 
**referral_organization_id** | **str** |  | [optional] 
**type** | **str** |  | [optional] 

## Example

```python
from suger_sdk_python.models.microsoft_solution import MicrosoftSolution

# TODO update the JSON string below
json = "{}"
# create an instance of MicrosoftSolution from a JSON string
microsoft_solution_instance = MicrosoftSolution.from_json(json)
# print the JSON string representation of the object
print(MicrosoftSolution.to_json())

# convert the object into a dict
microsoft_solution_dict = microsoft_solution_instance.to_dict()
# create an instance of MicrosoftSolution from a dict
microsoft_solution_from_dict = MicrosoftSolution.from_dict(microsoft_solution_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


