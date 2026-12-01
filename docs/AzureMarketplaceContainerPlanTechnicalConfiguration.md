# AzureMarketplaceContainerPlanTechnicalConfiguration


## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**var_schema** | **str** |  | [optional] 
**cluster_extension_type** | **str** |  | [optional] 
**cnab_references** | [**List[AzureMarketplaceCnabReference]**](AzureMarketplaceCnabReference.md) |  | [optional] 
**id** | **str** |  | [optional] 
**payload_type** | **str** |  | [optional] 
**plan** | **str** |  | [optional] 
**product** | **str** |  | [optional] 

## Example

```python
from suger_sdk_python.models.azure_marketplace_container_plan_technical_configuration import AzureMarketplaceContainerPlanTechnicalConfiguration

# TODO update the JSON string below
json = "{}"
# create an instance of AzureMarketplaceContainerPlanTechnicalConfiguration from a JSON string
azure_marketplace_container_plan_technical_configuration_instance = AzureMarketplaceContainerPlanTechnicalConfiguration.from_json(json)
# print the JSON string representation of the object
print(AzureMarketplaceContainerPlanTechnicalConfiguration.to_json())

# convert the object into a dict
azure_marketplace_container_plan_technical_configuration_dict = azure_marketplace_container_plan_technical_configuration_instance.to_dict()
# create an instance of AzureMarketplaceContainerPlanTechnicalConfiguration from a dict
azure_marketplace_container_plan_technical_configuration_from_dict = AzureMarketplaceContainerPlanTechnicalConfiguration.from_dict(azure_marketplace_container_plan_technical_configuration_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


