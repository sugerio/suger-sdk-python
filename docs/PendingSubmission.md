# PendingSubmission


## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**created_at** | **datetime** | CreatedAt is when the submission was created, if known. | [optional] 
**env** | **str** | Env is the environment the in-flight submission targets (\&quot;preview\&quot; | \&quot;live\&quot;). | [optional] 
**exists** | **bool** | Exists is true when there is an in-review or staged-but-not-live update. | [optional] 
**result** | **str** | Result of the submission (\&quot;pending\&quot; | \&quot;succeeded\&quot; | \&quot;failed\&quot;). | [optional] 
**status** | **str** | Status of the submission (\&quot;notStarted\&quot; | \&quot;running\&quot; | \&quot;completed\&quot;). | [optional] 
**submission_id** | **str** | SubmissionId is the partner submission identifier. | [optional] 

## Example

```python
from suger_sdk_python.models.pending_submission import PendingSubmission

# TODO update the JSON string below
json = "{}"
# create an instance of PendingSubmission from a JSON string
pending_submission_instance = PendingSubmission.from_json(json)
# print the JSON string representation of the object
print(PendingSubmission.to_json())

# convert the object into a dict
pending_submission_dict = pending_submission_instance.to_dict()
# create an instance of PendingSubmission from a dict
pending_submission_from_dict = PendingSubmission.from_dict(pending_submission_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


