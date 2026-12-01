# TypesEngagementInvitationPayload


## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**customer** | [**GithubComSugerioMarketplaceServicePkgIntegrationAceTypesEngagementCustomer**](GithubComSugerioMarketplaceServicePkgIntegrationAceTypesEngagementCustomer.md) | Contains information about the customer related to the opportunity in the Engagement Invitation. This data helps partners understand the customer’s profile and requirements. Type: EngagementCustomer object | [optional] 
**project** | [**GithubComSugerioMarketplaceServicePkgIntegrationAceTypesProjectDetails**](GithubComSugerioMarketplaceServicePkgIntegrationAceTypesProjectDetails.md) | Describes the project details associated with the opportunity, including the customer’s needs and the scope of work expected to be performed. Type: ProjectDetails object Required: No | [optional] 
**receiver_responsibilities** | **List[str]** | ReceiverResponsibilities Outlines the responsibilities or expectations of the receiver in the context of the invitation. Type: Array of strings Valid Values: Distributor | Reseller | Hardware Partner | Managed Service Provider | Software Partner             | Services Partner | Training Partner | Co-Sell Facilitator | Facilitator Required: Yes | [optional] 
**sender_contacts** | [**List[GithubComSugerioMarketplaceServicePkgIntegrationAceTypesContact]**](GithubComSugerioMarketplaceServicePkgIntegrationAceTypesContact.md) | Represents the contact details of the AWS representatives involved in sending the Engagement Invitation. These contacts are key stakeholders for the opportunity. Type: Array of SenderContact objects Array Members: Minimum number of 1 item. Maximum number of 3 items. Required: No | [optional] 

## Example

```python
from suger_sdk_python.models.types_engagement_invitation_payload import TypesEngagementInvitationPayload

# TODO update the JSON string below
json = "{}"
# create an instance of TypesEngagementInvitationPayload from a JSON string
types_engagement_invitation_payload_instance = TypesEngagementInvitationPayload.from_json(json)
# print the JSON string representation of the object
print(TypesEngagementInvitationPayload.to_json())

# convert the object into a dict
types_engagement_invitation_payload_dict = types_engagement_invitation_payload_instance.to_dict()
# create an instance of TypesEngagementInvitationPayload from a dict
types_engagement_invitation_payload_from_dict = TypesEngagementInvitationPayload.from_dict(types_engagement_invitation_payload_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


