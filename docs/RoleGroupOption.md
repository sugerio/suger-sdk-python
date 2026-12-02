# RoleGroupOption


## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**label** | **str** |  | [optional] 
**role** | [**UserRole**](UserRole.md) |  | [optional] 

## Example

```python
from suger_sdk_python.models.role_group_option import RoleGroupOption

# TODO update the JSON string below
json = "{}"
# create an instance of RoleGroupOption from a JSON string
role_group_option_instance = RoleGroupOption.from_json(json)
# print the JSON string representation of the object
print(RoleGroupOption.to_json())

# convert the object into a dict
role_group_option_dict = role_group_option_instance.to_dict()
# create an instance of RoleGroupOption from a dict
role_group_option_from_dict = RoleGroupOption.from_dict(role_group_option_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


