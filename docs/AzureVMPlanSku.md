# AzureVMPlanSku


## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**image_type** | **str** |  | [optional] 
**security_type** | **List[str]** |  | [optional] 
**sku_id** | **str** |  | [optional] 

## Example

```python
from suger_sdk_python.models.azure_vm_plan_sku import AzureVMPlanSku

# TODO update the JSON string below
json = "{}"
# create an instance of AzureVMPlanSku from a JSON string
azure_vm_plan_sku_instance = AzureVMPlanSku.from_json(json)
# print the JSON string representation of the object
print(AzureVMPlanSku.to_json())

# convert the object into a dict
azure_vm_plan_sku_dict = azure_vm_plan_sku_instance.to_dict()
# create an instance of AzureVMPlanSku from a dict
azure_vm_plan_sku_from_dict = AzureVMPlanSku.from_dict(azure_vm_plan_sku_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


