# StructsHubspotListFilterBranch


## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**filter_branch_operator** | **str** |  | [optional] 
**filter_branch_type** | **str** |  | [optional] 
**filter_branches** | [**List[StructsHubspotListFilterBranch]**](StructsHubspotListFilterBranch.md) |  | [optional] 
**filters** | [**List[StructsHubSpotListFilter]**](StructsHubSpotListFilter.md) |  | [optional] 

## Example

```python
from suger_sdk_python.models.structs_hubspot_list_filter_branch import StructsHubspotListFilterBranch

# TODO update the JSON string below
json = "{}"
# create an instance of StructsHubspotListFilterBranch from a JSON string
structs_hubspot_list_filter_branch_instance = StructsHubspotListFilterBranch.from_json(json)
# print the JSON string representation of the object
print(StructsHubspotListFilterBranch.to_json())

# convert the object into a dict
structs_hubspot_list_filter_branch_dict = structs_hubspot_list_filter_branch_instance.to_dict()
# create an instance of StructsHubspotListFilterBranch from a dict
structs_hubspot_list_filter_branch_from_dict = StructsHubspotListFilterBranch.from_dict(structs_hubspot_list_filter_branch_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


