# SugerTeamMember


## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**email** | **str** |  | [optional] 
**name** | **str** |  | [optional] 
**role** | **str** | Role is a system-set role, not user-editable: \&quot;Partner Manager\&quot; (always the first member), or one of the CRM roles a co-sell field mapping stamps on the people it maps from the org&#39;s CRM (PE-13050: \&quot;Opportunity Owner\&quot;, \&quot;Account Owner\&quot;, \&quot;CSM\&quot;, \&quot;Account Manager\&quot;). One email is one member: a person the CRM names who is already on the team takes the role on their own row, and a person named for several roles holds the first. The CRM sync replaces the holder of a role when the CRM names someone else, and never touches the first member or a member without a CRM role. | [optional] 
**title** | **str** |  | [optional] 

## Example

```python
from suger_sdk_python.models.suger_team_member import SugerTeamMember

# TODO update the JSON string below
json = "{}"
# create an instance of SugerTeamMember from a JSON string
suger_team_member_instance = SugerTeamMember.from_json(json)
# print the JSON string representation of the object
print(SugerTeamMember.to_json())

# convert the object into a dict
suger_team_member_dict = suger_team_member_instance.to_dict()
# create an instance of SugerTeamMember from a dict
suger_team_member_from_dict = SugerTeamMember.from_dict(suger_team_member_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


