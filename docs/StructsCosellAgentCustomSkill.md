# StructsCosellAgentCustomSkill


## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**enabled** | **bool** |  | [optional] 
**id** | **str** |  | 
**instructions** | **str** |  | [optional] 
**name** | **str** |  | 

## Example

```python
from suger_sdk_python.models.structs_cosell_agent_custom_skill import StructsCosellAgentCustomSkill

# TODO update the JSON string below
json = "{}"
# create an instance of StructsCosellAgentCustomSkill from a JSON string
structs_cosell_agent_custom_skill_instance = StructsCosellAgentCustomSkill.from_json(json)
# print the JSON string representation of the object
print(StructsCosellAgentCustomSkill.to_json())

# convert the object into a dict
structs_cosell_agent_custom_skill_dict = structs_cosell_agent_custom_skill_instance.to_dict()
# create an instance of StructsCosellAgentCustomSkill from a dict
structs_cosell_agent_custom_skill_from_dict = StructsCosellAgentCustomSkill.from_dict(structs_cosell_agent_custom_skill_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


