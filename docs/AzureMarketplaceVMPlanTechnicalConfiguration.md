# AzureMarketplaceVMPlanTechnicalConfiguration


## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**var_schema** | **str** |  | [optional] 
**id** | **str** |  | [optional] 
**plan** | **str** |  | [optional] 
**product** | **str** |  | [optional] 
**skus** | [**List[AzureVMPlanSku]**](AzureVMPlanSku.md) |  | [optional] 

## Example

```python
from suger_sdk_python.models.azure_marketplace_vm_plan_technical_configuration import AzureMarketplaceVMPlanTechnicalConfiguration

# TODO update the JSON string below
json = "{}"
# create an instance of AzureMarketplaceVMPlanTechnicalConfiguration from a JSON string
azure_marketplace_vm_plan_technical_configuration_instance = AzureMarketplaceVMPlanTechnicalConfiguration.from_json(json)
# print the JSON string representation of the object
print(AzureMarketplaceVMPlanTechnicalConfiguration.to_json())

# convert the object into a dict
azure_marketplace_vm_plan_technical_configuration_dict = azure_marketplace_vm_plan_technical_configuration_instance.to_dict()
# create an instance of AzureMarketplaceVMPlanTechnicalConfiguration from a dict
azure_marketplace_vm_plan_technical_configuration_from_dict = AzureMarketplaceVMPlanTechnicalConfiguration.from_dict(azure_marketplace_vm_plan_technical_configuration_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


