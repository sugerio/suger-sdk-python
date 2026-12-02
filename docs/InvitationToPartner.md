# InvitationToPartner


## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**assistance_request_code** | **str** |  | [optional] 
**details** | [**MicrosoftPartnerReferralDetail**](MicrosoftPartnerReferralDetail.md) |  | [optional] 
**notes** | **str** |  | [optional] 
**organization_id** | **str** |  | [optional] 
**organization_name** | **str** |  | [optional] 
**team** | [**List[MicrosoftPartnerReferralPerson]**](MicrosoftPartnerReferralPerson.md) |  | [optional] 

## Example

```python
from suger_sdk_python.models.invitation_to_partner import InvitationToPartner

# TODO update the JSON string below
json = "{}"
# create an instance of InvitationToPartner from a JSON string
invitation_to_partner_instance = InvitationToPartner.from_json(json)
# print the JSON string representation of the object
print(InvitationToPartner.to_json())

# convert the object into a dict
invitation_to_partner_dict = invitation_to_partner_instance.to_dict()
# create an instance of InvitationToPartner from a dict
invitation_to_partner_from_dict = InvitationToPartner.from_dict(invitation_to_partner_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


