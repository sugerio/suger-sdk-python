# RegionalRate

A per-region override of a metering dimension's unit price.

## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**rate** | **float** |  | [optional] 
**region** | **str** |  | [optional] 

## Example

```python
from suger_sdk_python.models.regional_rate import RegionalRate

# TODO update the JSON string below
json = "{}"
# create an instance of RegionalRate from a JSON string
regional_rate_instance = RegionalRate.from_json(json)
# print the JSON string representation of the object
print(RegionalRate.to_json())

# convert the object into a dict
regional_rate_dict = regional_rate_instance.to_dict()
# create an instance of RegionalRate from a dict
regional_rate_from_dict = RegionalRate.from_dict(regional_rate_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


