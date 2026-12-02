# CosellDuplicateGroup


## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**crm_id** | **str** |  | [optional] 
**crm_type** | **str** | \&quot;salesforce\&quot; or \&quot;hubspot\&quot; | [optional] 
**duplicates** | [**List[CosellDuplicateRef]**](CosellDuplicateRef.md) |  | [optional] 
**primary** | [**CosellDuplicateRef**](CosellDuplicateRef.md) |  | [optional] 
**reason** | **str** |  | [optional] 

## Example

```python
from suger_sdk_python.models.cosell_duplicate_group import CosellDuplicateGroup

# TODO update the JSON string below
json = "{}"
# create an instance of CosellDuplicateGroup from a JSON string
cosell_duplicate_group_instance = CosellDuplicateGroup.from_json(json)
# print the JSON string representation of the object
print(CosellDuplicateGroup.to_json())

# convert the object into a dict
cosell_duplicate_group_dict = cosell_duplicate_group_instance.to_dict()
# create an instance of CosellDuplicateGroup from a dict
cosell_duplicate_group_from_dict = CosellDuplicateGroup.from_dict(cosell_duplicate_group_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


