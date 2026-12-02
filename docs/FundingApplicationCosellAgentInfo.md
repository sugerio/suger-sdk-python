# FundingApplicationCosellAgentInfo


## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**approved_by** | **str** | ApprovedBy is the person who approved it; in AUTO, the person the run acted for. | [optional] 
**mode** | [**StructsCosellAgentMode**](StructsCosellAgentMode.md) |  | [optional] 
**referral_id** | **str** | ReferralID is the co-sell referral the application was filed for. | [optional] 
**run_id** | **str** | RunID is the agent run that proposed it (\&quot;chat\&quot; for one made in the co-sell chat). | [optional] 
**skill_id** | **str** | SkillID is the agent skill that proposed it. | [optional] 

## Example

```python
from suger_sdk_python.models.funding_application_cosell_agent_info import FundingApplicationCosellAgentInfo

# TODO update the JSON string below
json = "{}"
# create an instance of FundingApplicationCosellAgentInfo from a JSON string
funding_application_cosell_agent_info_instance = FundingApplicationCosellAgentInfo.from_json(json)
# print the JSON string representation of the object
print(FundingApplicationCosellAgentInfo.to_json())

# convert the object into a dict
funding_application_cosell_agent_info_dict = funding_application_cosell_agent_info_instance.to_dict()
# create an instance of FundingApplicationCosellAgentInfo from a dict
funding_application_cosell_agent_info_from_dict = FundingApplicationCosellAgentInfo.from_dict(funding_application_cosell_agent_info_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


