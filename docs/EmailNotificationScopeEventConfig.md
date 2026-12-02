# EmailNotificationScopeEventConfig


## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**bcc_recipients** | [**List[LibIdentityUser]**](LibIdentityUser.md) | The BCC email recipients for this scope. | [optional] 
**cc_recipients** | [**List[LibIdentityUser]**](LibIdentityUser.md) | The CC email recipients for this scope. | [optional] 
**crm_field_bcc_recipients** | [**List[CrmFieldRecipient]**](CrmFieldRecipient.md) |  | [optional] 
**crm_field_cc_recipients** | [**List[CrmFieldRecipient]**](CrmFieldRecipient.md) |  | [optional] 
**crm_field_recipients** | [**List[CrmFieldRecipient]**](CrmFieldRecipient.md) | CRM-resolved recipients evaluated at notification send time. Each entry is paired to one of TO/CC/BCC by the slice it lives in. | [optional] 
**enabled** | **bool** | Whether this specific scope is enabled for email notifications. When false, no emails are sent for events matching this scope. | [optional] 
**entity_field_bcc_recipients** | [**List[EntityFieldRecipient]**](EntityFieldRecipient.md) |  | [optional] 
**entity_field_cc_recipients** | [**List[EntityFieldRecipient]**](EntityFieldRecipient.md) |  | [optional] 
**entity_field_recipients** | [**List[EntityFieldRecipient]**](EntityFieldRecipient.md) | Entity-resolved recipients evaluated at notification send time against the trigger entity (offer / entitlement → parent offer / referral / revenue record + chain). Same channel-by-slice convention as the CRM slices. | [optional] 
**recipients** | [**List[LibIdentityUser]**](LibIdentityUser.md) | The TO email recipients for this scope. | [optional] 
**role_group_bcc_recipients** | [**List[RoleGroupRecipient]**](RoleGroupRecipient.md) |  | [optional] 
**role_group_cc_recipients** | [**List[RoleGroupRecipient]**](RoleGroupRecipient.md) |  | [optional] 
**role_group_recipients** | [**List[RoleGroupRecipient]**](RoleGroupRecipient.md) | Role-group recipients evaluated at notification send time against the org&#39;s user-membership table. No trigger-entity dependency — works on any scope whose entity type is in RoleGroupOptionsByEntityType. | [optional] 
**sender_email_provider** | [**NotificationSenderProvider**](NotificationSenderProvider.md) | Sender identity for this scope&#39;s emails. Empty means Suger&#39;s legacy SES no-reply sender (NotificationConfigInfo.DefaultSenderEmail; backwards- compatible default). FOURS is Suger&#39;s SES sender on the Fours notification domain (NotificationConfigInfo.FoursSenderEmail, CS-96853). Any other value sends \&quot;from\&quot; the org&#39;s connected integration. Notification senders are org-level only -- org Gmail (GOOGLE) or the org&#39;s verified custom domain (DNS). | [optional] 
**template_id** | **str** | The ID of the notification template assigned to this scope. Empty string means no custom template -- use default. | [optional] 

## Example

```python
from suger_sdk_python.models.email_notification_scope_event_config import EmailNotificationScopeEventConfig

# TODO update the JSON string below
json = "{}"
# create an instance of EmailNotificationScopeEventConfig from a JSON string
email_notification_scope_event_config_instance = EmailNotificationScopeEventConfig.from_json(json)
# print the JSON string representation of the object
print(EmailNotificationScopeEventConfig.to_json())

# convert the object into a dict
email_notification_scope_event_config_dict = email_notification_scope_event_config_instance.to_dict()
# create an instance of EmailNotificationScopeEventConfig from a dict
email_notification_scope_event_config_from_dict = EmailNotificationScopeEventConfig.from_dict(email_notification_scope_event_config_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


