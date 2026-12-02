# TypesEngagementInvitation


## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**arn** | **str** |  | [optional] 
**catalog** | **str** |  | [optional] 
**engagement_description** | **str** |  | [optional] 
**engagement_id** | **str** |  | [optional] 
**engagement_title** | **str** |  | [optional] 
**existing_members** | [**List[GithubComSugerioMarketplaceServicePkgIntegrationAceTypesEngagementMember]**](GithubComSugerioMarketplaceServicePkgIntegrationAceTypesEngagementMember.md) |  | [optional] 
**expiration_date** | **str** |  | [optional] 
**id** | **str** |  | [optional] 
**invitation_date** | **str** |  | [optional] 
**invitation_message** | **str** |  | [optional] 
**payload** | [**TypesEngagementInvitationPayload**](TypesEngagementInvitationPayload.md) | Represents the data payload of an Engagement Invitation for a specific opportunity. This contains detailed information that partners use to evaluate the engagement. | [optional] 
**payload_type** | **str** |  | [optional] 
**receiver** | [**GithubComSugerioMarketplaceServicePkgIntegrationAceTypesReceiver**](GithubComSugerioMarketplaceServicePkgIntegrationAceTypesReceiver.md) |  | [optional] 
**rejection_reason** | **str** |  | [optional] 
**sender_aws_account_id** | **str** |  | [optional] 
**sender_company_name** | **str** |  | [optional] 
**status** | **str** |  | [optional] 

## Example

```python
from suger_sdk_python.models.types_engagement_invitation import TypesEngagementInvitation

# TODO update the JSON string below
json = "{}"
# create an instance of TypesEngagementInvitation from a JSON string
types_engagement_invitation_instance = TypesEngagementInvitation.from_json(json)
# print the JSON string representation of the object
print(TypesEngagementInvitation.to_json())

# convert the object into a dict
types_engagement_invitation_dict = types_engagement_invitation_instance.to_dict()
# create an instance of TypesEngagementInvitation from a dict
types_engagement_invitation_from_dict = TypesEngagementInvitation.from_dict(types_engagement_invitation_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


