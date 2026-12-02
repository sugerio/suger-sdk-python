# CosellAccountMappingConfig


## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**account** | [**AccountFieldMapping**](AccountFieldMapping.md) |  | [optional] 
**crm_partner** | [**Partner**](Partner.md) |  | [optional] 
**last_validated_at** | **datetime** |  | [optional] 
**opportunity** | [**OpportunityFieldMapping**](OpportunityFieldMapping.md) |  | [optional] 

## Example

```python
from suger_sdk_python.models.cosell_account_mapping_config import CosellAccountMappingConfig

# TODO update the JSON string below
json = "{}"
# create an instance of CosellAccountMappingConfig from a JSON string
cosell_account_mapping_config_instance = CosellAccountMappingConfig.from_json(json)
# print the JSON string representation of the object
print(CosellAccountMappingConfig.to_json())

# convert the object into a dict
cosell_account_mapping_config_dict = cosell_account_mapping_config_instance.to_dict()
# create an instance of CosellAccountMappingConfig from a dict
cosell_account_mapping_config_from_dict = CosellAccountMappingConfig.from_dict(cosell_account_mapping_config_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


