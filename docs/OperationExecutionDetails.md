# OperationExecutionDetails


## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**new_workflow_started** | **bool** |  | [optional] 
**referral_id** | **str** | ReferralID is the created referral&#39;s id, set by the SUGER co-sell create so the caller can chain follow-up calls (e.g. InviteCosellPartners) onto the new engagement without re-querying. Empty elsewhere. | [optional] 
**run_id** | **str** |  | [optional] 
**slack_mirror_warning** | **str** | SlackMirrorWarning is a non-blocking advisory set when a SUGER co-sell console message was saved but could not be mirrored to the partner&#39;s Slack channel (no workspace connected, no channel mapped, bot not in the channel, or a transient post failure). Empty when the message mirrored or Slack is not involved. The console surfaces it as a warning toast; the message is always persisted regardless (best-effort mirror). | [optional] 
**status** | **str** |  | [optional] 
**workflow_id** | **str** |  | [optional] 

## Example

```python
from suger_sdk_python.models.operation_execution_details import OperationExecutionDetails

# TODO update the JSON string below
json = "{}"
# create an instance of OperationExecutionDetails from a JSON string
operation_execution_details_instance = OperationExecutionDetails.from_json(json)
# print the JSON string representation of the object
print(OperationExecutionDetails.to_json())

# convert the object into a dict
operation_execution_details_dict = operation_execution_details_instance.to_dict()
# create an instance of OperationExecutionDetails from a dict
operation_execution_details_from_dict = OperationExecutionDetails.from_dict(operation_execution_details_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


