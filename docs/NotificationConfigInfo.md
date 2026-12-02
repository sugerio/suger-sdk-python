# NotificationConfigInfo


## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**all_email_notification_scopes** | [**List[NotificationScope]**](NotificationScope.md) | All available email notification scopes for the organization. It is used to populate the UI. | [optional] 
**crm_field_options_by_crm** | **Dict[str, List[CrmFieldOption]]** | CrmFieldOptionsByCrm is a read-only capability map keyed by CrmSource. Per-org integration-filtered: only CRM keys whose service&#x3D;CRM integration exists for the org are emitted. Drives the FE&#39;s \&quot;+ Add dynamic recipient ▾ → Salesforce / HubSpot ▸\&quot; branches. Ignored on inbound (PATCH) requests. | [optional] 
**days_to_expire_soon_offer_workflow_notification** | **int** | The number of days before offer expiration to trigger the workflow notification. Only applicable when EnableExpireSoonOfferWorkflowNotification is true. Default is 7 days if not specified. | [optional] 
**default_sender_email** | **str** | DefaultSenderEmail is the read-only \&quot;from\&quot; address used when a scope&#39;s senderEmailProvider is empty: Suger&#39;s legacy SES no-reply address, e.g. \&quot;no-reply@suger.cloud\&quot; (\&quot;Fours legacy\&quot; in the console). Set by the GetNotificationConfigInfo handler from the environment&#39;s SES domain so the FE can show the concrete address. Ignored on inbound (PATCH) requests. | [optional] 
**disable_email_notification_on_offer_ready** | **bool** | Deprecated: retired control with no readers. It was the off-switch for the automatic offer-ready / resale-authorization-active contact emails; under config-governed enforcement (sugerio/artifacts:designs/email-config-enforcement) those emails are the PENDING_ACCEPTANCE.OFFER and ACTIVE.OFFER rows, governed by their toggle and recipients. Kept only so stored organization JSON keeps round-tripping; delete after post-cutover burn-in. | [optional] 
**email_notification_scope_event_configs** | [**Dict[str, EmailNotificationScopeEventConfig]**](EmailNotificationScopeEventConfig.md) | The per-scope-event email notification configurations. The key is the NotificationScope (e.g., \&quot;CREATE.OFFER\&quot;). Each scope has its own independent config with enabled state, recipients, and optional template override. | [optional] 
**enable_email_notification** | **bool** | Enable to email notification events to organization admins/editors. The default is false, and does not send emails to organization admins/editors. | [optional] 
**enable_expire_soon_offer_workflow_notification** | **bool** | Enable to send workflow notifications when offers are expiring soon. The default is false, and does not send expire soon offer workflow notifications. | [optional] 
**enable_webhook_notification** | **bool** | Enable the product whitelist for the webhook notification. The default is false, and allow all the products notifications sent via webhook. | [optional] 
**entity_field_options** | **Dict[str, List[EntityFieldOption]]** | EntityFieldOptions is a read-only capability map keyed by EntityType. Set by the GetNotificationConfigInfo handler from the package constant EntityFieldOptionsByEntityType. Drives the FE&#39;s \&quot;+ Add dynamic recipient ▾ → Offer ▸\&quot; branch. Ignored on inbound (PATCH) requests. | [optional] 
**fours_sender_email** | **str** | FoursSenderEmail is the read-only \&quot;from\&quot; address used when a scope&#39;s senderEmailProvider is FOURS: Suger&#39;s SES no-reply address on the Fours notification domain, e.g. \&quot;no-reply@notification.fours.com\&quot; (\&quot;Fours default\&quot;, the recommended sender, CS-96853). Set by the GetNotificationConfigInfo handler from the environment&#39;s notification SES domain; omitted when the environment has none, in which case the FOURS provider is rejected on save. Ignored on inbound (PATCH) requests. | [optional] 
**role_group_options_by_entity_type** | **Dict[str, List[RoleGroupOption]]** | RoleGroupOptionsByEntityType is a read-only capability map keyed by EntityType. Set by the GetNotificationConfigInfo handler from the package constant RoleGroupOptionsByEntityType. Drives the FE&#39;s \&quot;+ Add dynamic recipient ▾ → Role Group ▸\&quot; branch. Ignored on inbound (PATCH) requests. | [optional] 
**support_slack_channel_id** | **str** | ID of slack channel for suger customer support | [optional] 
**webhook_product_whitelist** | **List[str]** | The product whitelist (suger Product Id) for the webhook notification. If the product is not in the whitelist, the notification will be sent via webhook. | [optional] 

## Example

```python
from suger_sdk_python.models.notification_config_info import NotificationConfigInfo

# TODO update the JSON string below
json = "{}"
# create an instance of NotificationConfigInfo from a JSON string
notification_config_info_instance = NotificationConfigInfo.from_json(json)
# print the JSON string representation of the object
print(NotificationConfigInfo.to_json())

# convert the object into a dict
notification_config_info_dict = notification_config_info_instance.to_dict()
# create an instance of NotificationConfigInfo from a dict
notification_config_info_from_dict = NotificationConfigInfo.from_dict(notification_config_info_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


