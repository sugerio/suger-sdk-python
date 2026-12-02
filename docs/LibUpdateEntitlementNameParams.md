# LibUpdateEntitlementNameParams


## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**id** | **str** |  | [optional] 
**name** | **str** |  | [optional] 
**organization_id** | **str** |  | [optional] 

## Example

```python
from suger_sdk_python.models.lib_update_entitlement_name_params import LibUpdateEntitlementNameParams

# TODO update the JSON string below
json = "{}"
# create an instance of LibUpdateEntitlementNameParams from a JSON string
lib_update_entitlement_name_params_instance = LibUpdateEntitlementNameParams.from_json(json)
# print the JSON string representation of the object
print(LibUpdateEntitlementNameParams.to_json())

# convert the object into a dict
lib_update_entitlement_name_params_dict = lib_update_entitlement_name_params_instance.to_dict()
# create an instance of LibUpdateEntitlementNameParams from a dict
lib_update_entitlement_name_params_from_dict = LibUpdateEntitlementNameParams.from_dict(lib_update_entitlement_name_params_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


