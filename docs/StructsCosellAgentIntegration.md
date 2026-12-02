# StructsCosellAgentIntegration


## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**mode** | [**StructsCosellAgentAccessMode**](StructsCosellAgentAccessMode.md) |  | 
**partner** | **str** |  | 
**partner_id** | **str** | PartnerID names which of the org&#39;s connections for this partner and service the agent uses, for an org that has several (two Salesforce orgs, two Slack workspaces). Without it the AI service cannot tell them apart and the agent runs without that integration. The agent uses one connection per partner and service, so an integration is listed once whatever its PartnerID. | [optional] 
**service** | **str** |  | 

## Example

```python
from suger_sdk_python.models.structs_cosell_agent_integration import StructsCosellAgentIntegration

# TODO update the JSON string below
json = "{}"
# create an instance of StructsCosellAgentIntegration from a JSON string
structs_cosell_agent_integration_instance = StructsCosellAgentIntegration.from_json(json)
# print the JSON string representation of the object
print(StructsCosellAgentIntegration.to_json())

# convert the object into a dict
structs_cosell_agent_integration_dict = structs_cosell_agent_integration_instance.to_dict()
# create an instance of StructsCosellAgentIntegration from a dict
structs_cosell_agent_integration_from_dict = StructsCosellAgentIntegration.from_dict(structs_cosell_agent_integration_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


