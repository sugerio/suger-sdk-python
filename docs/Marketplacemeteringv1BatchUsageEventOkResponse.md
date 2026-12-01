# Marketplacemeteringv1BatchUsageEventOkResponse


## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**count** | **int** |  | [optional] 
**result** | [**List[Marketplacemeteringv1UsageBatchEventOkMessage]**](Marketplacemeteringv1UsageBatchEventOkMessage.md) |  | [optional] 

## Example

```python
from suger_sdk_python.models.marketplacemeteringv1_batch_usage_event_ok_response import Marketplacemeteringv1BatchUsageEventOkResponse

# TODO update the JSON string below
json = "{}"
# create an instance of Marketplacemeteringv1BatchUsageEventOkResponse from a JSON string
marketplacemeteringv1_batch_usage_event_ok_response_instance = Marketplacemeteringv1BatchUsageEventOkResponse.from_json(json)
# print the JSON string representation of the object
print(Marketplacemeteringv1BatchUsageEventOkResponse.to_json())

# convert the object into a dict
marketplacemeteringv1_batch_usage_event_ok_response_dict = marketplacemeteringv1_batch_usage_event_ok_response_instance.to_dict()
# create an instance of Marketplacemeteringv1BatchUsageEventOkResponse from a dict
marketplacemeteringv1_batch_usage_event_ok_response_from_dict = Marketplacemeteringv1BatchUsageEventOkResponse.from_dict(marketplacemeteringv1_batch_usage_event_ok_response_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


