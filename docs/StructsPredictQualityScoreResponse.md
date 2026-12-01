# StructsPredictQualityScoreResponse


## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**bucket** | **str** | Bucket is the predicted band: LOWEST, LOW, MEDIUM, HIGH, HIGHEST. | [optional] 
**dimensions** | [**List[StructsQualityScoreDimension]**](StructsQualityScoreDimension.md) | Dimensions is the per-rubric-dimension breakdown. | [optional] 
**fixes** | [**List[StructsQualityScoreFix]**](StructsQualityScoreFix.md) | Fixes are prioritized suggestions, each tagged with the points it adds. | [optional] 
**gate** | [**List[StructsQualityScoreGateIssue]**](StructsQualityScoreGateIssue.md) | Gate lists deterministic issues; non-empty means Score is 0. | [optional] 
**score** | **int** | Score is the predicted AWS opportunity quality score, 0-100. | [optional] 
**verdict** | **str** | Verdict is a one-line human summary. | [optional] 

## Example

```python
from suger_sdk_python.models.structs_predict_quality_score_response import StructsPredictQualityScoreResponse

# TODO update the JSON string below
json = "{}"
# create an instance of StructsPredictQualityScoreResponse from a JSON string
structs_predict_quality_score_response_instance = StructsPredictQualityScoreResponse.from_json(json)
# print the JSON string representation of the object
print(StructsPredictQualityScoreResponse.to_json())

# convert the object into a dict
structs_predict_quality_score_response_dict = structs_predict_quality_score_response_instance.to_dict()
# create an instance of StructsPredictQualityScoreResponse from a dict
structs_predict_quality_score_response_from_dict = StructsPredictQualityScoreResponse.from_dict(structs_predict_quality_score_response_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


