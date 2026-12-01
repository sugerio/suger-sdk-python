# SugerCosellConversation


## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**author_email** | **str** | email at post time | [optional] 
**author_id** | **str** | identity.user.id | [optional] 
**author_name** | **str** | display name at post time | [optional] 
**author_org_id** | **str** | org id of the posting side | [optional] 
**body** | **str** | plain text; rendered as text on the frontend | [optional] 
**created_at** | **datetime** |  | [optional] 
**id** | **str** | UUID generated server-side. | [optional] 
**parent_id** | **str** | PE-10525 threading + Slack sync (all optional, zero migration): | [optional] 
**slack_channel_id** | **str** | which channel this thread lives in | [optional] 
**slack_message_ts** | **str** | this message&#39;s ts; also dedups the inbound pull | [optional] 
**slack_thread_ts** | **str** | Slack sync coordinates, stamped by SyncOutbound after a successful mirror. A mirrored message lives in exactly one Slack channel (the engagement&#39;s shared partner channel), so a single set of scalars is sufficient. | [optional] 
**source** | [**SugerCosellConversationSource**](SugerCosellConversationSource.md) | where the message was posted from | [optional] 
**visibility** | [**CosellConversationVisibility**](CosellConversationVisibility.md) | \&quot;\&quot; treated as \&quot;all\&quot;; root-level (replies inherit) | [optional] 

## Example

```python
from suger_sdk_python.models.suger_cosell_conversation import SugerCosellConversation

# TODO update the JSON string below
json = "{}"
# create an instance of SugerCosellConversation from a JSON string
suger_cosell_conversation_instance = SugerCosellConversation.from_json(json)
# print the JSON string representation of the object
print(SugerCosellConversation.to_json())

# convert the object into a dict
suger_cosell_conversation_dict = suger_cosell_conversation_instance.to_dict()
# create an instance of SugerCosellConversation from a dict
suger_cosell_conversation_from_dict = SugerCosellConversation.from_dict(suger_cosell_conversation_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


