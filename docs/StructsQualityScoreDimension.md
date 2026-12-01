# StructsQualityScoreDimension


## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**earned** | **int** |  | [optional] 
**name** | **str** |  | [optional] 
**weight** | **int** |  | [optional] 

## Example

```python
from suger_sdk_python.models.structs_quality_score_dimension import StructsQualityScoreDimension

# TODO update the JSON string below
json = "{}"
# create an instance of StructsQualityScoreDimension from a JSON string
structs_quality_score_dimension_instance = StructsQualityScoreDimension.from_json(json)
# print the JSON string representation of the object
print(StructsQualityScoreDimension.to_json())

# convert the object into a dict
structs_quality_score_dimension_dict = structs_quality_score_dimension_instance.to_dict()
# create an instance of StructsQualityScoreDimension from a dict
structs_quality_score_dimension_from_dict = StructsQualityScoreDimension.from_dict(structs_quality_score_dimension_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


