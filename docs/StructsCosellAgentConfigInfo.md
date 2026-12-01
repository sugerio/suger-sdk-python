# StructsCosellAgentConfigInfo


## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**custom_skills** | [**List[StructsCosellAgentCustomSkill]**](StructsCosellAgentCustomSkill.md) | CustomSkills are the skills the org&#39;s admins wrote. Any mix of standard and custom skills may be on. | [optional] 
**enabled** | **bool** | Enabled turns the agent on for the org. Off by default. | [optional] 
**integrations** | [**List[StructsCosellAgentIntegration]**](StructsCosellAgentIntegration.md) | Integrations are the outside systems the agent may use, each Read-only, Edit or Full, as far as that integration&#39;s own actions reach. Selected means enabled. | [optional] 
**knowledge_bases** | [**List[StructsCosellAgentKnowledgeBase]**](StructsCosellAgentKnowledgeBase.md) | KnowledgeBases are the org&#39;s Insulin knowledge bases the agent may use, each Read or Edit. | [optional] 
**mode** | [**StructsCosellAgentMode**](StructsCosellAgentMode.md) | Mode is REVIEW (the default) or AUTO. | [optional] 
**model** | **str** | Model is the AI model the agent runs on, as the AI service lists it (e.g. \&quot;gpt-5.4\&quot;). Empty means the default: Suger&#39;s hosted model, or the org&#39;s own when it has one. | [optional] 
**nightly_run** | **bool** | NightlyRun runs the agent by itself every night (between 2 and 4 AM Pacific) while it is enabled. Off by default: an org opts in, so it spends AI credit only when it wants to. | [optional] 
**nightly_run_at** | **datetime** | NightlyRunAt is when nightly runs were turned on. Set by the server with NightlyRunBy. | [optional] 
**nightly_run_by** | **str** | NightlyRunBy is the user who turned nightly runs on; each nightly run acts as them. Set by the server when a save turns nightly runs on; a value sent in the request is ignored. | [optional] 
**standard_skills** | **Dict[str, bool]** | StandardSkills holds the standard skills the org turned on or off, by skill id. A standard skill missing from the map is on. | [optional] 

## Example

```python
from suger_sdk_python.models.structs_cosell_agent_config_info import StructsCosellAgentConfigInfo

# TODO update the JSON string below
json = "{}"
# create an instance of StructsCosellAgentConfigInfo from a JSON string
structs_cosell_agent_config_info_instance = StructsCosellAgentConfigInfo.from_json(json)
# print the JSON string representation of the object
print(StructsCosellAgentConfigInfo.to_json())

# convert the object into a dict
structs_cosell_agent_config_info_dict = structs_cosell_agent_config_info_instance.to_dict()
# create an instance of StructsCosellAgentConfigInfo from a dict
structs_cosell_agent_config_info_from_dict = StructsCosellAgentConfigInfo.from_dict(structs_cosell_agent_config_info_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


