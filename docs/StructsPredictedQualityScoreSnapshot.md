# StructsPredictedQualityScoreSnapshot


## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**bucket** | **str** | Bucket is the predicted band: LOWEST, LOW, MEDIUM, HIGH, HIGHEST. | [optional] 
**predicted_at** | **datetime** | PredictedAt is when the prediction was made. | [optional] 
**score** | **int** | Score is the predicted quality score, 0-100. | [optional] 

## Example

```python
from suger_sdk_python.models.structs_predicted_quality_score_snapshot import StructsPredictedQualityScoreSnapshot

# TODO update the JSON string below
json = "{}"
# create an instance of StructsPredictedQualityScoreSnapshot from a JSON string
structs_predicted_quality_score_snapshot_instance = StructsPredictedQualityScoreSnapshot.from_json(json)
# print the JSON string representation of the object
print(StructsPredictedQualityScoreSnapshot.to_json())

# convert the object into a dict
structs_predicted_quality_score_snapshot_dict = structs_predicted_quality_score_snapshot_instance.to_dict()
# create an instance of StructsPredictedQualityScoreSnapshot from a dict
structs_predicted_quality_score_snapshot_from_dict = StructsPredictedQualityScoreSnapshot.from_dict(structs_predicted_quality_score_snapshot_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


