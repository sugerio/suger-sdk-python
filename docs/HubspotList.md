# HubspotList


## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**created_at** | **datetime** |  | [optional] 
**created_by_id** | **str** |  | [optional] 
**deleted_at** | **datetime** |  | [optional] 
**filter_branch** | [**StructsHubspotListFilterBranch**](StructsHubspotListFilterBranch.md) | Required parameters when creating a list that processingType is DYNAMIC or SNAPSHOT | [optional] 
**filters_updated_at** | **datetime** |  | [optional] 
**list_id** | **str** |  | [optional] 
**list_version** | **int** |  | [optional] 
**name** | **str** | Required parameters when creating a list | [optional] 
**object_type_id** | **str** | Required parameters when creating a list | [optional] 
**processing_status** | **str** |  | [optional] 
**processing_type** | **str** | Required parameters when creating a list | [optional] 
**size** | **int** |  | [optional] 
**updated_at** | **datetime** |  | [optional] 
**updated_by_id** | **str** |  | [optional] 

## Example

```python
from suger_sdk_python.models.hubspot_list import HubspotList

# TODO update the JSON string below
json = "{}"
# create an instance of HubspotList from a JSON string
hubspot_list_instance = HubspotList.from_json(json)
# print the JSON string representation of the object
print(HubspotList.to_json())

# convert the object into a dict
hubspot_list_dict = hubspot_list_instance.to_dict()
# create an instance of HubspotList from a dict
hubspot_list_from_dict = HubspotList.from_dict(hubspot_list_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


