# MicrosoftSolutionIdentifier


## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**id** | **str** |  | [optional] 
**type** | **str** |  | [optional] 

## Example

```python
from suger_sdk_python.models.microsoft_solution_identifier import MicrosoftSolutionIdentifier

# TODO update the JSON string below
json = "{}"
# create an instance of MicrosoftSolutionIdentifier from a JSON string
microsoft_solution_identifier_instance = MicrosoftSolutionIdentifier.from_json(json)
# print the JSON string representation of the object
print(MicrosoftSolutionIdentifier.to_json())

# convert the object into a dict
microsoft_solution_identifier_dict = microsoft_solution_identifier_instance.to_dict()
# create an instance of MicrosoftSolutionIdentifier from a dict
microsoft_solution_identifier_from_dict = MicrosoftSolutionIdentifier.from_dict(microsoft_solution_identifier_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


