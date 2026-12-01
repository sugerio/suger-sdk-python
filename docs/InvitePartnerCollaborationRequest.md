# InvitePartnerCollaborationRequest


## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**assistance_request_code** | **str** | Help type | 
**currency** | **str** |  | 
**deal_value** | **float** |  | 
**estimated_close_date** | **str** | Deal details for partner | 
**notes** | **str** |  | 
**partner_organization_id** | **str** | Partner info | 
**partner_organization_name** | **str** |  | 
**solutions** | [**List[MicrosoftPartnerReferralSolution]**](MicrosoftPartnerReferralSolution.md) |  | 
**team** | [**List[MicrosoftPartnerReferralPerson]**](MicrosoftPartnerReferralPerson.md) | Team and Solutions | 

## Example

```python
from suger_sdk_python.models.invite_partner_collaboration_request import InvitePartnerCollaborationRequest

# TODO update the JSON string below
json = "{}"
# create an instance of InvitePartnerCollaborationRequest from a JSON string
invite_partner_collaboration_request_instance = InvitePartnerCollaborationRequest.from_json(json)
# print the JSON string representation of the object
print(InvitePartnerCollaborationRequest.to_json())

# convert the object into a dict
invite_partner_collaboration_request_dict = invite_partner_collaboration_request_instance.to_dict()
# create an instance of InvitePartnerCollaborationRequest from a dict
invite_partner_collaboration_request_from_dict = InvitePartnerCollaborationRequest.from_dict(invite_partner_collaboration_request_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


