# StructsHubspotListFilterOption


## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**operation_type** | **str** |  | [optional] 
**operator** | **str** |  | [optional] 
**value** | **object** |  | [optional] 
**values** | **List[object]** |  | [optional] 

## Example

```python
from suger_sdk_python.models.structs_hubspot_list_filter_option import StructsHubspotListFilterOption

# TODO update the JSON string below
json = "{}"
# create an instance of StructsHubspotListFilterOption from a JSON string
structs_hubspot_list_filter_option_instance = StructsHubspotListFilterOption.from_json(json)
# print the JSON string representation of the object
print(StructsHubspotListFilterOption.to_json())

# convert the object into a dict
structs_hubspot_list_filter_option_dict = structs_hubspot_list_filter_option_instance.to_dict()
# create an instance of StructsHubspotListFilterOption from a dict
structs_hubspot_list_filter_option_from_dict = StructsHubspotListFilterOption.from_dict(structs_hubspot_list_filter_option_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


