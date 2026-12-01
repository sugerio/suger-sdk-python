# DimensionTagConfig


## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**name** | **str** | Name is the display name of the config (e.g. \&quot;AWS Bedrock mapping\&quot;). | [optional] 
**partner** | [**Partner**](Partner.md) | Partner is the cloud this config head belongs to (AWS/AZURE/GCP). | [optional] 

## Example

```python
from suger_sdk_python.models.dimension_tag_config import DimensionTagConfig

# TODO update the JSON string below
json = "{}"
# create an instance of DimensionTagConfig from a JSON string
dimension_tag_config_instance = DimensionTagConfig.from_json(json)
# print the JSON string representation of the object
print(DimensionTagConfig.to_json())

# convert the object into a dict
dimension_tag_config_dict = dimension_tag_config_instance.to_dict()
# create an instance of DimensionTagConfig from a dict
dimension_tag_config_from_dict = DimensionTagConfig.from_dict(dimension_tag_config_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


