# Marketplacemeteringv1UsageEventConflictResponse


## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**additional_info** | [**Marketplacemeteringv1UsageEventConflictResponseAdditionalInfo**](Marketplacemeteringv1UsageEventConflictResponseAdditionalInfo.md) |  | [optional] 
**code** | **str** |  | [optional] 
**message** | **str** |  | [optional] 

## Example

```python
from suger_sdk_python.models.marketplacemeteringv1_usage_event_conflict_response import Marketplacemeteringv1UsageEventConflictResponse

# TODO update the JSON string below
json = "{}"
# create an instance of Marketplacemeteringv1UsageEventConflictResponse from a JSON string
marketplacemeteringv1_usage_event_conflict_response_instance = Marketplacemeteringv1UsageEventConflictResponse.from_json(json)
# print the JSON string representation of the object
print(Marketplacemeteringv1UsageEventConflictResponse.to_json())

# convert the object into a dict
marketplacemeteringv1_usage_event_conflict_response_dict = marketplacemeteringv1_usage_event_conflict_response_instance.to_dict()
# create an instance of Marketplacemeteringv1UsageEventConflictResponse from a dict
marketplacemeteringv1_usage_event_conflict_response_from_dict = Marketplacemeteringv1UsageEventConflictResponse.from_dict(marketplacemeteringv1_usage_event_conflict_response_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


