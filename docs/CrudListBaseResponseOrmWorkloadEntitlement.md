# CrudListBaseResponseOrmWorkloadEntitlement


## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**data** | [**List[OrmWorkloadEntitlement]**](OrmWorkloadEntitlement.md) |  | [optional] 
**page_number** | **int** |  | [optional] 
**page_size** | **int** |  | [optional] 
**total_count** | **int** | TotalCount is the number of matching rows, counted up to orm.ListCountCap. When TotalCountCapped is true it is that cap rather than the real total. | [optional] 
**total_count_capped** | **bool** | TotalCountCapped reports that more rows match than TotalCount says: the count stopped at orm.ListCountCap because an exact total costs a full scan of everything the filter matches. Clients should present TotalCount as a lower bound (\&quot;10,000+\&quot;) when this is set. Omitted when false, so clients that predate the field are unaffected. | [optional] 

## Example

```python
from suger_sdk_python.models.crud_list_base_response_orm_workload_entitlement import CrudListBaseResponseOrmWorkloadEntitlement

# TODO update the JSON string below
json = "{}"
# create an instance of CrudListBaseResponseOrmWorkloadEntitlement from a JSON string
crud_list_base_response_orm_workload_entitlement_instance = CrudListBaseResponseOrmWorkloadEntitlement.from_json(json)
# print the JSON string representation of the object
print(CrudListBaseResponseOrmWorkloadEntitlement.to_json())

# convert the object into a dict
crud_list_base_response_orm_workload_entitlement_dict = crud_list_base_response_orm_workload_entitlement_instance.to_dict()
# create an instance of CrudListBaseResponseOrmWorkloadEntitlement from a dict
crud_list_base_response_orm_workload_entitlement_from_dict = CrudListBaseResponseOrmWorkloadEntitlement.from_dict(crud_list_base_response_orm_workload_entitlement_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


