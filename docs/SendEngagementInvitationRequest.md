# SendEngagementInvitationRequest


## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**notes** | **str** | Notes is a personalized message to include with the invitation. Length: 1-255 characters. | 
**partner_aws_account_id** | **str** | PartnerAwsAccountID is the 12-digit AWS Account ID of the partner to invite. This should be a partner from the partner_connection table. | 
**partner_engagement_type** | **str** | PartnerEngagementType specifies the engagement type/responsibility expected from the partner. This field is required for sending engagement invitations. Valid values: Distributor, Reseller, Hardware Partner, Managed Service Provider, Software Partner, Services Partner, Training Partner, Co-Sell Facilitator, Facilitator. | 
**referral_id** | **str** | ReferralID is the Suger referral ID (the referral must already be submitted to AWS and have an engagement ID). | 
**sender_email** | **str** | SenderEmail is the email address of the person sending the invitation. This field is required for sending engagement invitations. | 
**sender_first_name** | **str** | SenderFirstName is the first name of the person sending the invitation. | [optional] 
**sender_last_name** | **str** | SenderLastName is the last name of the person sending the invitation. | [optional] 
**sender_phone_number** | **str** | SenderPhoneNumber is the phone number of the person sending the invitation. | [optional] 
**sender_title** | **str** | SenderTitle is the job title of the person sending the invitation. | [optional] 

## Example

```python
from suger_sdk_python.models.send_engagement_invitation_request import SendEngagementInvitationRequest

# TODO update the JSON string below
json = "{}"
# create an instance of SendEngagementInvitationRequest from a JSON string
send_engagement_invitation_request_instance = SendEngagementInvitationRequest.from_json(json)
# print the JSON string representation of the object
print(SendEngagementInvitationRequest.to_json())

# convert the object into a dict
send_engagement_invitation_request_dict = send_engagement_invitation_request_instance.to_dict()
# create an instance of SendEngagementInvitationRequest from a dict
send_engagement_invitation_request_from_dict = SendEngagementInvitationRequest.from_dict(send_engagement_invitation_request_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


