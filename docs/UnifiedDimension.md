# UnifiedDimension


## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**category** | **str** |  | [optional] 
**description** | **str** |  | [optional] 
**key** | **str** | locator: AWS dimension key / Azure custom-meter key / GCP metric id | [optional] 
**name** | **str** | Name, Category, Unit and Description are only used when creating a brand-new AWS dimension. Unit defaults to \&quot;Units\&quot; and Description defaults to Name when omitted. | [optional] 
**rate** | **float** | unit price | [optional] 
**regional_rates** | [**List[RegionalRate]**](RegionalRate.md) | RegionalRates sets per-region prices that replace Rate in the listed regions. AWS private offers only. A listed region is added or repriced; a region not listed keeps its current price. Rate must be sent as well and non-zero (the current rate to leave the default price unchanged). | [optional] 
**unit** | **str** |  | [optional] 

## Example

```python
from suger_sdk_python.models.unified_dimension import UnifiedDimension

# TODO update the JSON string below
json = "{}"
# create an instance of UnifiedDimension from a JSON string
unified_dimension_instance = UnifiedDimension.from_json(json)
# print the JSON string representation of the object
print(UnifiedDimension.to_json())

# convert the object into a dict
unified_dimension_dict = unified_dimension_instance.to_dict()
# create an instance of UnifiedDimension from a dict
unified_dimension_from_dict = UnifiedDimension.from_dict(unified_dimension_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


