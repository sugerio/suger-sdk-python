# StructsQualityScoreFix


## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**var_field** | **str** | Field is the ACE opportunity field path the fix applies to (e.g. Project.CustomerBusinessProblem, LifeCycle.NextSteps), so the UI can offer to apply a draft or jump to the field. Empty when unknown. | [optional] 
**field_label** | **str** | FieldLabel is the form display name of Field (e.g. \&quot;Customer business problem\&quot;), for showing to sellers instead of the JSON path. | [optional] 
**points** | **int** |  | [optional] 
**suggestion** | **str** |  | [optional] 

## Example

```python
from suger_sdk_python.models.structs_quality_score_fix import StructsQualityScoreFix

# TODO update the JSON string below
json = "{}"
# create an instance of StructsQualityScoreFix from a JSON string
structs_quality_score_fix_instance = StructsQualityScoreFix.from_json(json)
# print the JSON string representation of the object
print(StructsQualityScoreFix.to_json())

# convert the object into a dict
structs_quality_score_fix_dict = structs_quality_score_fix_instance.to_dict()
# create an instance of StructsQualityScoreFix from a dict
structs_quality_score_fix_from_dict = StructsQualityScoreFix.from_dict(structs_quality_score_fix_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


