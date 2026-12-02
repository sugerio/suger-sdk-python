# ThirdPartySolution


## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**identifiers** | [**List[MicrosoftSolutionIdentifier]**](MicrosoftSolutionIdentifier.md) |  | [optional] 
**incentives** | **List[object]** |  | [optional] 
**mpn_id** | **str** |  | [optional] 
**name** | **str** |  | [optional] 
**price_list_name** | **str** |  | [optional] 
**publisher_name** | **str** |  | [optional] 
**referral_organization_id** | **str** |  | [optional] 
**type** | **str** |  | [optional] 

## Example

```python
from suger_sdk_python.models.third_party_solution import ThirdPartySolution

# TODO update the JSON string below
json = "{}"
# create an instance of ThirdPartySolution from a JSON string
third_party_solution_instance = ThirdPartySolution.from_json(json)
# print the JSON string representation of the object
print(ThirdPartySolution.to_json())

# convert the object into a dict
third_party_solution_dict = third_party_solution_instance.to_dict()
# create an instance of ThirdPartySolution from a dict
third_party_solution_from_dict = ThirdPartySolution.from_dict(third_party_solution_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


