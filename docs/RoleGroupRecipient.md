# RoleGroupRecipient


## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**label** | **str** | FE-supplied display label | [optional] 
**role** | [**UserRole**](UserRole.md) | ADMIN | EDITOR (Deploy 1) | [optional] 

## Example

```python
from suger_sdk_python.models.role_group_recipient import RoleGroupRecipient

# TODO update the JSON string below
json = "{}"
# create an instance of RoleGroupRecipient from a JSON string
role_group_recipient_instance = RoleGroupRecipient.from_json(json)
# print the JSON string representation of the object
print(RoleGroupRecipient.to_json())

# convert the object into a dict
role_group_recipient_dict = role_group_recipient_instance.to_dict()
# create an instance of RoleGroupRecipient from a dict
role_group_recipient_from_dict = RoleGroupRecipient.from_dict(role_group_recipient_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


