# CosellDuplicateSummary


## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**groups** | [**List[CosellDuplicateGroup]**](CosellDuplicateGroup.md) |  | [optional] 
**total_duplicates** | **int** |  | [optional] 

## Example

```python
from suger_sdk_python.models.cosell_duplicate_summary import CosellDuplicateSummary

# TODO update the JSON string below
json = "{}"
# create an instance of CosellDuplicateSummary from a JSON string
cosell_duplicate_summary_instance = CosellDuplicateSummary.from_json(json)
# print the JSON string representation of the object
print(CosellDuplicateSummary.to_json())

# convert the object into a dict
cosell_duplicate_summary_dict = cosell_duplicate_summary_instance.to_dict()
# create an instance of CosellDuplicateSummary from a dict
cosell_duplicate_summary_from_dict = CosellDuplicateSummary.from_dict(cosell_duplicate_summary_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


