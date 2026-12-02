# StructsBiStrMap


## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**backward** | **Dict[str, str]** |  | [optional] 
**forward** | **Dict[str, str]** |  | [optional] 

## Example

```python
from suger_sdk_python.models.structs_bi_str_map import StructsBiStrMap

# TODO update the JSON string below
json = "{}"
# create an instance of StructsBiStrMap from a JSON string
structs_bi_str_map_instance = StructsBiStrMap.from_json(json)
# print the JSON string representation of the object
print(StructsBiStrMap.to_json())

# convert the object into a dict
structs_bi_str_map_dict = structs_bi_str_map_instance.to_dict()
# create an instance of StructsBiStrMap from a dict
structs_bi_str_map_from_dict = StructsBiStrMap.from_dict(structs_bi_str_map_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


