# UnifiedPriceResult


## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**change** | **str** |  | [optional] 
**target** | **str** |  | [optional] 

## Example

```python
from suger_sdk_python.models.unified_price_result import UnifiedPriceResult

# TODO update the JSON string below
json = "{}"
# create an instance of UnifiedPriceResult from a JSON string
unified_price_result_instance = UnifiedPriceResult.from_json(json)
# print the JSON string representation of the object
print(UnifiedPriceResult.to_json())

# convert the object into a dict
unified_price_result_dict = unified_price_result_instance.to_dict()
# create an instance of UnifiedPriceResult from a dict
unified_price_result_from_dict = UnifiedPriceResult.from_dict(unified_price_result_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


