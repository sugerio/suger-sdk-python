# ListOrganizationsByUserRow


## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**allowed_auth_methods** | **List[str]** |  | [optional] 
**auth_id** | **str** |  | [optional] 
**created_by** | **str** |  | [optional] 
**creation_time** | **datetime** |  | [optional] 
**description** | **str** |  | [optional] 
**email_domain** | **str** |  | [optional] 
**environment** | [**OrganizationEnvironment**](OrganizationEnvironment.md) |  | [optional] 
**expire_at** | **datetime** | nullable | [optional] 
**id** | **str** |  | [optional] 
**info** | [**OrganizationInfo**](OrganizationInfo.md) |  | [optional] 
**join_organization_time** | **datetime** |  | [optional] 
**last_update_time** | **datetime** |  | [optional] 
**name** | **str** |  | [optional] 
**status** | **str** |  | [optional] 
**type** | [**OrganizationType**](OrganizationType.md) |  | [optional] 
**user_email** | **str** |  | [optional] 
**user_id** | **str** |  | [optional] 
**user_name** | **str** | The following fields are not included in the DB schema. | [optional] 
**user_role** | **str** |  | [optional] 
**website** | **str** |  | [optional] 

## Example

```python
from suger_sdk_python.models.list_organizations_by_user_row import ListOrganizationsByUserRow

# TODO update the JSON string below
json = "{}"
# create an instance of ListOrganizationsByUserRow from a JSON string
list_organizations_by_user_row_instance = ListOrganizationsByUserRow.from_json(json)
# print the JSON string representation of the object
print(ListOrganizationsByUserRow.to_json())

# convert the object into a dict
list_organizations_by_user_row_dict = list_organizations_by_user_row_instance.to_dict()
# create an instance of ListOrganizationsByUserRow from a dict
list_organizations_by_user_row_from_dict = ListOrganizationsByUserRow.from_dict(list_organizations_by_user_row_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


