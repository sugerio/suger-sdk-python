# CosellAgentRejection


## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**at** | **datetime** |  | 
**by** | **str** |  | [optional] 
**reason** | **str** |  | [optional] 

## Example

```python
from suger_sdk_python.models.cosell_agent_rejection import CosellAgentRejection

# TODO update the JSON string below
json = "{}"
# create an instance of CosellAgentRejection from a JSON string
cosell_agent_rejection_instance = CosellAgentRejection.from_json(json)
# print the JSON string representation of the object
print(CosellAgentRejection.to_json())

# convert the object into a dict
cosell_agent_rejection_dict = cosell_agent_rejection_instance.to_dict()
# create an instance of CosellAgentRejection from a dict
cosell_agent_rejection_from_dict = CosellAgentRejection.from_dict(cosell_agent_rejection_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


