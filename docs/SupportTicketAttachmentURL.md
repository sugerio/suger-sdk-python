# SupportTicketAttachmentURL


## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**expires_in** | **int** | ExpiresIn is how long the URL stays valid, in seconds. | [optional] 
**url** | **str** |  | [optional] 

## Example

```python
from suger_sdk_python.models.support_ticket_attachment_url import SupportTicketAttachmentURL

# TODO update the JSON string below
json = "{}"
# create an instance of SupportTicketAttachmentURL from a JSON string
support_ticket_attachment_url_instance = SupportTicketAttachmentURL.from_json(json)
# print the JSON string representation of the object
print(SupportTicketAttachmentURL.to_json())

# convert the object into a dict
support_ticket_attachment_url_dict = support_ticket_attachment_url_instance.to_dict()
# create an instance of SupportTicketAttachmentURL from a dict
support_ticket_attachment_url_from_dict = SupportTicketAttachmentURL.from_dict(support_ticket_attachment_url_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


