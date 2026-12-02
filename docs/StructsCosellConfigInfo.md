# StructsCosellConfigInfo


## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**cloud_partner** | [**Partner**](Partner.md) |  | [optional] 
**crm_partner** | [**Partner**](Partner.md) |  | [optional] 
**info** | [**StructsCosellPairConfigInfo**](StructsCosellPairConfigInfo.md) |  | [optional] 

## Example

```python
from suger_sdk_python.models.structs_cosell_config_info import StructsCosellConfigInfo

# TODO update the JSON string below
json = "{}"
# create an instance of StructsCosellConfigInfo from a JSON string
structs_cosell_config_info_instance = StructsCosellConfigInfo.from_json(json)
# print the JSON string representation of the object
print(StructsCosellConfigInfo.to_json())

# convert the object into a dict
structs_cosell_config_info_dict = structs_cosell_config_info_instance.to_dict()
# create an instance of StructsCosellConfigInfo from a dict
structs_cosell_config_info_from_dict = StructsCosellConfigInfo.from_dict(structs_cosell_config_info_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


