# CosellActionsData


## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**action_required** | [**List[CosellActionReferral]**](CosellActionReferral.md) |  | [optional] 
**duplicates** | [**CosellDuplicateSummary**](CosellDuplicateSummary.md) |  | [optional] 
**failure_reasons** | [**List[CosellFailureReason]**](CosellFailureReason.md) |  | [optional] 
**pending_acceptance** | [**List[CosellActionReferral]**](CosellActionReferral.md) |  | [optional] 

## Example

```python
from suger_sdk_python.models.cosell_actions_data import CosellActionsData

# TODO update the JSON string below
json = "{}"
# create an instance of CosellActionsData from a JSON string
cosell_actions_data_instance = CosellActionsData.from_json(json)
# print the JSON string representation of the object
print(CosellActionsData.to_json())

# convert the object into a dict
cosell_actions_data_dict = cosell_actions_data_instance.to_dict()
# create an instance of CosellActionsData from a dict
cosell_actions_data_from_dict = CosellActionsData.from_dict(cosell_actions_data_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


