# AwsPercentageRange


## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**default_value** | **str** |  | [optional] 
**max_value** | **str** |  | [optional] 
**min_value** | **str** |  | [optional] 

## Example

```python
from suger_sdk_python.models.aws_percentage_range import AwsPercentageRange

# TODO update the JSON string below
json = "{}"
# create an instance of AwsPercentageRange from a JSON string
aws_percentage_range_instance = AwsPercentageRange.from_json(json)
# print the JSON string representation of the object
print(AwsPercentageRange.to_json())

# convert the object into a dict
aws_percentage_range_dict = aws_percentage_range_instance.to_dict()
# create an instance of AwsPercentageRange from a dict
aws_percentage_range_from_dict = AwsPercentageRange.from_dict(aws_percentage_range_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


