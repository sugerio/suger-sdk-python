# StructsCosellAwsAccountMappingConfig


## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**conditions** | **str** | Conditions is a SOQL condition on the Account, checked like the Auto-Share condition. | [optional] 
**enabled** | **bool** |  | [optional] 

## Example

```python
from suger_sdk_python.models.structs_cosell_aws_account_mapping_config import StructsCosellAwsAccountMappingConfig

# TODO update the JSON string below
json = "{}"
# create an instance of StructsCosellAwsAccountMappingConfig from a JSON string
structs_cosell_aws_account_mapping_config_instance = StructsCosellAwsAccountMappingConfig.from_json(json)
# print the JSON string representation of the object
print(StructsCosellAwsAccountMappingConfig.to_json())

# convert the object into a dict
structs_cosell_aws_account_mapping_config_dict = structs_cosell_aws_account_mapping_config_instance.to_dict()
# create an instance of StructsCosellAwsAccountMappingConfig from a dict
structs_cosell_aws_account_mapping_config_from_dict = StructsCosellAwsAccountMappingConfig.from_dict(structs_cosell_aws_account_mapping_config_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


