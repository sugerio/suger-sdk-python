# StructsCosellAutoUpdateAccountConfig


## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**condition** | [**StructsCosellAutoUpdateAccountCondition**](StructsCosellAutoUpdateAccountCondition.md) |  | [optional] 
**enabled** | **bool** |  | [optional] 
**fillers** | **List[Dict[str, object]]** |  | [optional] 

## Example

```python
from suger_sdk_python.models.structs_cosell_auto_update_account_config import StructsCosellAutoUpdateAccountConfig

# TODO update the JSON string below
json = "{}"
# create an instance of StructsCosellAutoUpdateAccountConfig from a JSON string
structs_cosell_auto_update_account_config_instance = StructsCosellAutoUpdateAccountConfig.from_json(json)
# print the JSON string representation of the object
print(StructsCosellAutoUpdateAccountConfig.to_json())

# convert the object into a dict
structs_cosell_auto_update_account_config_dict = structs_cosell_auto_update_account_config_instance.to_dict()
# create an instance of StructsCosellAutoUpdateAccountConfig from a dict
structs_cosell_auto_update_account_config_from_dict = StructsCosellAutoUpdateAccountConfig.from_dict(structs_cosell_auto_update_account_config_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


