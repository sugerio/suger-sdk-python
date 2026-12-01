# Operation


## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**child_completed** | **int** |  | [optional] 
**child_failed** | **int** | ChildFailed sums Failed + Terminated + TimedOut + Canceled. | [optional] 
**child_offset_token** | **str** | Pagination token for the next page of ChildWorkflowOperations. Empty string means no more pages. Pass back as &#x60;childOffsetToken&#x60; query param. | [optional] 
**child_total** | **int** | Aggregate child counts from the visibility index. Populated alongside ChildWorkflowOperations when the parent is a batch workflow. Use these for total/success/failure stats rather than len(ChildWorkflowOperations). &#x60;omitempty&#x60; is intentionally omitted: callers distinguish \&quot;BE populated these\&quot; from \&quot;fall back\&quot; by field presence, so zero must round-trip. | [optional] 
**child_workflow_operations** | [**List[Operation]**](Operation.md) | Only populated if it has child workflows. Otherwise it is nil. May be a truncated page; ChildTotal/ChildCompleted/ChildFailed reflect the full aggregate from Temporal&#39;s visibility index. | [optional] 
**end_time** | **datetime** |  | [optional] 
**id** | **str** | Operation ID. | [optional] 
**memo** | **Dict[str, object]** |  | [optional] 
**message** | **str** |  | [optional] 
**name** | **str** |  | [optional] 
**run_id** | **str** | Run ID. | [optional] 
**start_time** | **datetime** |  | [optional] 
**status** | **str** |  | [optional] 
**type** | [**OperationType**](OperationType.md) |  | [optional] 

## Example

```python
from suger_sdk_python.models.operation import Operation

# TODO update the JSON string below
json = "{}"
# create an instance of Operation from a JSON string
operation_instance = Operation.from_json(json)
# print the JSON string representation of the object
print(Operation.to_json())

# convert the object into a dict
operation_dict = operation_instance.to_dict()
# create an instance of Operation from a dict
operation_from_dict = Operation.from_dict(operation_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


