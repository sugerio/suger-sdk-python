# SugerCosellAgentFact


## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**fact** | **str** |  | 
**source** | **str** |  | [optional] 

## Example

```python
from suger_sdk_python.models.suger_cosell_agent_fact import SugerCosellAgentFact

# TODO update the JSON string below
json = "{}"
# create an instance of SugerCosellAgentFact from a JSON string
suger_cosell_agent_fact_instance = SugerCosellAgentFact.from_json(json)
# print the JSON string representation of the object
print(SugerCosellAgentFact.to_json())

# convert the object into a dict
suger_cosell_agent_fact_dict = suger_cosell_agent_fact_instance.to_dict()
# create an instance of SugerCosellAgentFact from a dict
suger_cosell_agent_fact_from_dict = SugerCosellAgentFact.from_dict(suger_cosell_agent_fact_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


