# SupportTicket


## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**assignee** | **str** | Assignee is the ID of the Suger user assigned by staff. Empty when unassigned. | [optional] 
**assignee_name** | **str** | AssigneeName is assignee resolved to a person — \&quot;First Last\&quot;, else the email, else the raw id. Read-only; set only in staff list and detail responses. | [optional] 
**attachments** | [**List[SupportTicketAttachment]**](SupportTicketAttachment.md) |  | [optional] 
**close_time** | **datetime** |  | [optional] 
**comments** | [**List[SupportTicketComment]**](SupportTicketComment.md) |  | [optional] 
**content_error_code** | **str** |  | [optional] 
**content_operation** | [**StructsSupportContentOperation**](StructsSupportContentOperation.md) |  | [optional] 
**content_state** | **str** |  | [optional] 
**creation_time** | **datetime** |  | [optional] 
**creator** | **str** |  | [optional] 
**creator_name** | **str** | CreatorName is creator resolved to a person — \&quot;First Last\&quot;, else the email, else the raw id. Read-only; set only in staff list and detail responses. | [optional] 
**description** | **str** |  | [optional] 
**due_time** | **datetime** |  | [optional] 
**github_issue_number** | **int** | GithubIssueNumber is the number of the GitHub issue behind the ticket. Staff responses only; absent until the issue exists. | [optional] 
**id** | **str** |  | [optional] 
**name** | **str** |  | [optional] 
**organization_id** | **str** |  | [optional] 
**organization_name** | **str** | OrganizationName is organizationId resolved to the organization&#39;s name. | [optional] 
**priority** | [**SupportTicketPriority**](SupportTicketPriority.md) |  | [optional] 
**product_manager_id** | **str** |  | [optional] 
**product_manager_name** | **str** |  | [optional] 
**sprint_number** | **int** |  | [optional] 
**status** | [**SupportTicketStatus**](SupportTicketStatus.md) |  | [optional] 
**sync_state** | **str** |  | [optional] 
**tags** | **List[str]** | Tags are the ticket&#39;s lowercase labels ([a-z0-9-]), mirrored from/to the GitHub issue&#39;s labels. Nil/empty when the ticket has no tags. | [optional] 
**task_type** | [**SupportTicketTaskType**](SupportTicketTaskType.md) |  | [optional] 
**watcher_names** | **List[str]** | WatcherNames is watchers resolved to people, positionally aligned with watchers — each entry is \&quot;First Last\&quot;, else the email, else the raw id when it resolves to nobody. Read-only; set only in staff list and detail responses. Nil/empty when the ticket has no watchers. | [optional] 
**watchers** | **List[str]** |  | [optional] 

## Example

```python
from suger_sdk_python.models.support_ticket import SupportTicket

# TODO update the JSON string below
json = "{}"
# create an instance of SupportTicket from a JSON string
support_ticket_instance = SupportTicket.from_json(json)
# print the JSON string representation of the object
print(SupportTicket.to_json())

# convert the object into a dict
support_ticket_dict = support_ticket_instance.to_dict()
# create an instance of SupportTicket from a dict
support_ticket_from_dict = SupportTicket.from_dict(support_ticket_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


