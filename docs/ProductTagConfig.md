# ProductTagConfig


## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**name** | **str** | Name is the display name of the config. | [optional] 
**partner** | [**Partner**](Partner.md) | Partner is the cloud this config head belongs to (AWS/AZURE/GCP). | [optional] 

## Example

```python
from suger_sdk_python.models.product_tag_config import ProductTagConfig

# TODO update the JSON string below
json = "{}"
# create an instance of ProductTagConfig from a JSON string
product_tag_config_instance = ProductTagConfig.from_json(json)
# print the JSON string representation of the object
print(ProductTagConfig.to_json())

# convert the object into a dict
product_tag_config_dict = product_tag_config_instance.to_dict()
# create an instance of ProductTagConfig from a dict
product_tag_config_from_dict = ProductTagConfig.from_dict(product_tag_config_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


