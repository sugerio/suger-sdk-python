# CosellAccountMappingConfig


## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**account** | [**AccountFieldMapping**](AccountFieldMapping.md) | Account and Opportunity are the old six-slot mappings. Read only while Fields is not saved. | [optional] 
**aws_account_mapping_auto_share** | [**StructsCosellAwsAccountMappingConfig**](StructsCosellAwsAccountMappingConfig.md) | AwsAccountMappingAutoShare shares the Salesforce Accounts that match a condition to AWS Account Mapping. Salesforce only. | [optional] 
**crm_partner** | [**Partner**](Partner.md) |  | [optional] 
**fields** | **List[Dict[str, object]]** | Fields is the unified Salesforce mapping read by Contacts, Lead Enrichment and AWS Account Mapping: one field-mapping row per target. Absent (null) means not saved yet: every feature then reads its old mapping (the Account and Opportunity slots above, and Lead Enrichment&#39;s own field mapping). An empty list ([]) is a saved mapping with no rows, which stays apart from never saved. Salesforce only. See cosell_account_mapping_fields.go for the targets and the row forms. | [optional] 
**last_validated_at** | **datetime** |  | [optional] 
**opportunity** | [**OpportunityFieldMapping**](OpportunityFieldMapping.md) |  | [optional] 
**saved_at** | **datetime** | SavedAt is when a Salesforce entry was last saved (server time, set on save). Until the unified rows are first saved, a target the Contacts slots and Lead Enrichment&#39;s mapping set differently goes to the one saved last (see LegacyAccountMappingFields). Zero for an entry saved before this existed. | [optional] 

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


