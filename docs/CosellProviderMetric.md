# CosellProviderMetric


## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**lost_count** | **int** |  | [optional] 
**partner** | **str** |  | [optional] 
**total_count** | **int** |  | [optional] 
**win_rate** | **str** |  | [optional] 
**win_rate_trend** | **str** |  | [optional] 
**won_count** | **int** |  | [optional] 

## Example

```python
from suger_sdk_python.models.cosell_provider_metric import CosellProviderMetric

# TODO update the JSON string below
json = "{}"
# create an instance of CosellProviderMetric from a JSON string
cosell_provider_metric_instance = CosellProviderMetric.from_json(json)
# print the JSON string representation of the object
print(CosellProviderMetric.to_json())

# convert the object into a dict
cosell_provider_metric_dict = cosell_provider_metric_instance.to_dict()
# create an instance of CosellProviderMetric from a dict
cosell_provider_metric_from_dict = CosellProviderMetric.from_dict(cosell_provider_metric_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


