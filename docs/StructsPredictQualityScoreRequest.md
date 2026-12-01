# StructsPredictQualityScoreRequest


## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**opportunity** | **object** | Opportunity is the ACE opportunity draft (AceOpportunityV2 shape). | [optional] 

## Example

```python
from suger_sdk_python.models.structs_predict_quality_score_request import StructsPredictQualityScoreRequest

# TODO update the JSON string below
json = "{}"
# create an instance of StructsPredictQualityScoreRequest from a JSON string
structs_predict_quality_score_request_instance = StructsPredictQualityScoreRequest.from_json(json)
# print the JSON string representation of the object
print(StructsPredictQualityScoreRequest.to_json())

# convert the object into a dict
structs_predict_quality_score_request_dict = structs_predict_quality_score_request_instance.to_dict()
# create an instance of StructsPredictQualityScoreRequest from a dict
structs_predict_quality_score_request_from_dict = StructsPredictQualityScoreRequest.from_dict(structs_predict_quality_score_request_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


