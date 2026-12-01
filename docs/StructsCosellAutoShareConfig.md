# StructsCosellAutoShareConfig


## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**auto_connect_managed_account** | **bool** | AutoConnectManagedAccount is an Azure-only sub-option of Auto Share. When true, the Azure Auto Share workflow resolves the CRM-mapped customer against Microsoft&#39;s Managed Accounts catalog before submission and, on a clear single name-equivalent match, overwrites the referral&#39;s CustomerProfile with the canonical Microsoft account (name, account number, MACC eligibility). Only applies to IP Co-sell referrals; Private and Services Co-sell are skipped regardless of this flag. AWS/GCP cosell flows ignore this field. Defaults false; toggling off takes effect on the next Auto Share run. Surfaces UI risk copy because the Microsoft Customer field is immutable after submission. | [optional] 
**auto_share_hubspot_lists** | [**List[StructsCosellAutoShareHubspotListConfig]**](StructsCosellAutoShareHubspotListConfig.md) |  | [optional] 
**conditions** | **str** |  | [optional] 
**enabled** | **bool** |  | [optional] 
**frequency** | **str** |  | [optional] 

## Example

```python
from suger_sdk_python.models.structs_cosell_auto_share_config import StructsCosellAutoShareConfig

# TODO update the JSON string below
json = "{}"
# create an instance of StructsCosellAutoShareConfig from a JSON string
structs_cosell_auto_share_config_instance = StructsCosellAutoShareConfig.from_json(json)
# print the JSON string representation of the object
print(StructsCosellAutoShareConfig.to_json())

# convert the object into a dict
structs_cosell_auto_share_config_dict = structs_cosell_auto_share_config_instance.to_dict()
# create an instance of StructsCosellAutoShareConfig from a dict
structs_cosell_auto_share_config_from_dict = StructsCosellAutoShareConfig.from_dict(structs_cosell_auto_share_config_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


