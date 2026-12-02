# SugerInvitedByInfo


## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**organization_id** | **str** |  | [optional] 
**organization_name** | **str** |  | [optional] 

## Example

```python
from suger_sdk_python.models.suger_invited_by_info import SugerInvitedByInfo

# TODO update the JSON string below
json = "{}"
# create an instance of SugerInvitedByInfo from a JSON string
suger_invited_by_info_instance = SugerInvitedByInfo.from_json(json)
# print the JSON string representation of the object
print(SugerInvitedByInfo.to_json())

# convert the object into a dict
suger_invited_by_info_dict = suger_invited_by_info_instance.to_dict()
# create an instance of SugerInvitedByInfo from a dict
suger_invited_by_info_from_dict = SugerInvitedByInfo.from_dict(suger_invited_by_info_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


