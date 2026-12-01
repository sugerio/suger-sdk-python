# TypesRebateExtension


## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**comments** | **str** |  | [optional] 
**extension_reason** | **str** |  | [optional] 
**extension_rejection_reason** | **str** |  | [optional] 
**extension_status** | **str** |  | [optional] 
**request_number** | **str** |  | [optional] 

## Example

```python
from suger_sdk_python.models.types_rebate_extension import TypesRebateExtension

# TODO update the JSON string below
json = "{}"
# create an instance of TypesRebateExtension from a JSON string
types_rebate_extension_instance = TypesRebateExtension.from_json(json)
# print the JSON string representation of the object
print(TypesRebateExtension.to_json())

# convert the object into a dict
types_rebate_extension_dict = types_rebate_extension_instance.to_dict()
# create an instance of TypesRebateExtension from a dict
types_rebate_extension_from_dict = TypesRebateExtension.from_dict(types_rebate_extension_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


