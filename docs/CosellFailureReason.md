# CosellFailureReason


## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**agent_id** | **str** | AgentID is unused and always empty. It referenced the legacy AI agent registry, which was deleted in PR 7849; nothing writes or reads this field. Retained only to avoid a breaking shape change to the published SDK. | [optional] 
**count** | **int** |  | [optional] 
**error_message** | **str** |  | [optional] 
**referrals** | [**List[CosellFailureRef]**](CosellFailureRef.md) |  | [optional] 

## Example

```python
from suger_sdk_python.models.cosell_failure_reason import CosellFailureReason

# TODO update the JSON string below
json = "{}"
# create an instance of CosellFailureReason from a JSON string
cosell_failure_reason_instance = CosellFailureReason.from_json(json)
# print the JSON string representation of the object
print(CosellFailureReason.to_json())

# convert the object into a dict
cosell_failure_reason_dict = cosell_failure_reason_instance.to_dict()
# create an instance of CosellFailureReason from a dict
cosell_failure_reason_from_dict = CosellFailureReason.from_dict(cosell_failure_reason_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


