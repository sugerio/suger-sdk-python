# CosellAgentRunSnapshot


## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**aws_score** | **int** |  | [optional] 
**aws_score_synced_at** | **datetime** | AwsScoreSyncedAt is when Suger last saw AWS&#39;s score change before this snapshot. | [optional] 
**cosell_motion** | **str** |  | [optional] 
**rescored_at** | **datetime** | RescoredAt is when AWS last changed the score or motion (After only). | [optional] 
**stage** | **str** |  | [optional] 

## Example

```python
from suger_sdk_python.models.cosell_agent_run_snapshot import CosellAgentRunSnapshot

# TODO update the JSON string below
json = "{}"
# create an instance of CosellAgentRunSnapshot from a JSON string
cosell_agent_run_snapshot_instance = CosellAgentRunSnapshot.from_json(json)
# print the JSON string representation of the object
print(CosellAgentRunSnapshot.to_json())

# convert the object into a dict
cosell_agent_run_snapshot_dict = cosell_agent_run_snapshot_instance.to_dict()
# create an instance of CosellAgentRunSnapshot from a dict
cosell_agent_run_snapshot_from_dict = CosellAgentRunSnapshot.from_dict(cosell_agent_run_snapshot_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


