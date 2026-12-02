# AzureMarketplaceCnabReference


## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**digest** | **str** |  | [optional] 
**registry_name** | **str** |  | [optional] 
**repository_name** | **str** |  | [optional] 
**resource_group_name** | **str** |  | [optional] 
**subscription_id** | **str** |  | [optional] 
**tag** | **str** |  | [optional] 
**tenant_id** | **str** |  | [optional] 

## Example

```python
from suger_sdk_python.models.azure_marketplace_cnab_reference import AzureMarketplaceCnabReference

# TODO update the JSON string below
json = "{}"
# create an instance of AzureMarketplaceCnabReference from a JSON string
azure_marketplace_cnab_reference_instance = AzureMarketplaceCnabReference.from_json(json)
# print the JSON string representation of the object
print(AzureMarketplaceCnabReference.to_json())

# convert the object into a dict
azure_marketplace_cnab_reference_dict = azure_marketplace_cnab_reference_instance.to_dict()
# create an instance of AzureMarketplaceCnabReference from a dict
azure_marketplace_cnab_reference_from_dict = AzureMarketplaceCnabReference.from_dict(azure_marketplace_cnab_reference_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


