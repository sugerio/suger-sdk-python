# CosellTrendBucket


## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**var_date** | **str** |  | [optional] 
**lost_count** | **int** |  | [optional] 
**referral_count** | **int** |  | [optional] 
**won_count** | **int** |  | [optional] 

## Example

```python
from suger_sdk_python.models.cosell_trend_bucket import CosellTrendBucket

# TODO update the JSON string below
json = "{}"
# create an instance of CosellTrendBucket from a JSON string
cosell_trend_bucket_instance = CosellTrendBucket.from_json(json)
# print the JSON string representation of the object
print(CosellTrendBucket.to_json())

# convert the object into a dict
cosell_trend_bucket_dict = cosell_trend_bucket_instance.to_dict()
# create an instance of CosellTrendBucket from a dict
cosell_trend_bucket_from_dict = CosellTrendBucket.from_dict(cosell_trend_bucket_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


