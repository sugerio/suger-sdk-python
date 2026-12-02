# TypesWinLossInfo


## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**lost_main_reason** | **str** |  | [optional] 
**lost_reason** | **str** |  | [optional] 
**lost_rejected_reason_details** | **str** |  | [optional] 
**win_loss_additional_context** | **str** |  | [optional] 
**win_loss_products** | **List[str]** |  | [optional] 
**win_main_reason** | **str** |  | [optional] 
**won_reason** | **str** |  | [optional] 

## Example

```python
from suger_sdk_python.models.types_win_loss_info import TypesWinLossInfo

# TODO update the JSON string below
json = "{}"
# create an instance of TypesWinLossInfo from a JSON string
types_win_loss_info_instance = TypesWinLossInfo.from_json(json)
# print the JSON string representation of the object
print(TypesWinLossInfo.to_json())

# convert the object into a dict
types_win_loss_info_dict = types_win_loss_info_instance.to_dict()
# create an instance of TypesWinLossInfo from a dict
types_win_loss_info_from_dict = TypesWinLossInfo.from_dict(types_win_loss_info_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


