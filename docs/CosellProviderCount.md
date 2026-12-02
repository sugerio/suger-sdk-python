# CosellProviderCount


## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**count** | **int** |  | [optional] 
**partner** | **str** |  | [optional] 

## Example

```python
from suger_sdk_python.models.cosell_provider_count import CosellProviderCount

# TODO update the JSON string below
json = "{}"
# create an instance of CosellProviderCount from a JSON string
cosell_provider_count_instance = CosellProviderCount.from_json(json)
# print the JSON string representation of the object
print(CosellProviderCount.to_json())

# convert the object into a dict
cosell_provider_count_dict = cosell_provider_count_instance.to_dict()
# create an instance of CosellProviderCount from a dict
cosell_provider_count_from_dict = CosellProviderCount.from_dict(cosell_provider_count_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


