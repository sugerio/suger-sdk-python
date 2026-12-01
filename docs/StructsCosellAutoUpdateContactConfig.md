# StructsCosellAutoUpdateContactConfig


## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**account_or_company_id** | **str** |  | [optional] 
**contacts_to_update** | **List[str]** |  | [optional] 
**enabled** | **bool** |  | [optional] 

## Example

```python
from suger_sdk_python.models.structs_cosell_auto_update_contact_config import StructsCosellAutoUpdateContactConfig

# TODO update the JSON string below
json = "{}"
# create an instance of StructsCosellAutoUpdateContactConfig from a JSON string
structs_cosell_auto_update_contact_config_instance = StructsCosellAutoUpdateContactConfig.from_json(json)
# print the JSON string representation of the object
print(StructsCosellAutoUpdateContactConfig.to_json())

# convert the object into a dict
structs_cosell_auto_update_contact_config_dict = structs_cosell_auto_update_contact_config_instance.to_dict()
# create an instance of StructsCosellAutoUpdateContactConfig from a dict
structs_cosell_auto_update_contact_config_from_dict = StructsCosellAutoUpdateContactConfig.from_dict(structs_cosell_auto_update_contact_config_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


