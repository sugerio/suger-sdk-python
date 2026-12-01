# PreCheckCrossCloudConflictInfo


## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**creation_time** | **datetime** | When the conflict was detected. | [optional] 
**entity_id** | **str** | The Suger ID of the conflicting record. | [optional] 
**entity_type** | [**EntityType**](EntityType.md) | The type of the conflicting record: OFFER. | [optional] 
**match_type** | [**PreCheckCrossCloudConflictMatchType**](PreCheckCrossCloudConflictMatchType.md) | How the conflict was matched. | [optional] 
**match_value** | **str** | The value that matched. | [optional] 
**partner** | [**Partner**](Partner.md) | The cloud marketplace where the conflicting record was found. | [optional] 
**skipped_action** | [**PreCheckCrossCloudConflictAction**](PreCheckCrossCloudConflictAction.md) | The automated action that was skipped. | [optional] 
**skipped_stage** | **str** | The marketplace stage the referral was blocked from moving into. | [optional] 

## Example

```python
from suger_sdk_python.models.pre_check_cross_cloud_conflict_info import PreCheckCrossCloudConflictInfo

# TODO update the JSON string below
json = "{}"
# create an instance of PreCheckCrossCloudConflictInfo from a JSON string
pre_check_cross_cloud_conflict_info_instance = PreCheckCrossCloudConflictInfo.from_json(json)
# print the JSON string representation of the object
print(PreCheckCrossCloudConflictInfo.to_json())

# convert the object into a dict
pre_check_cross_cloud_conflict_info_dict = pre_check_cross_cloud_conflict_info_instance.to_dict()
# create an instance of PreCheckCrossCloudConflictInfo from a dict
pre_check_cross_cloud_conflict_info_from_dict = PreCheckCrossCloudConflictInfo.from_dict(pre_check_cross_cloud_conflict_info_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


