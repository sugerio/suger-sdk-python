# StructsHubSpotListFilter


## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**filter_type** | **str** |  | [optional] 
**operation** | [**StructsHubspotListFilterOption**](StructsHubspotListFilterOption.md) |  | [optional] 
**var_property** | **str** |  | [optional] 

## Example

```python
from suger_sdk_python.models.structs_hub_spot_list_filter import StructsHubSpotListFilter

# TODO update the JSON string below
json = "{}"
# create an instance of StructsHubSpotListFilter from a JSON string
structs_hub_spot_list_filter_instance = StructsHubSpotListFilter.from_json(json)
# print the JSON string representation of the object
print(StructsHubSpotListFilter.to_json())

# convert the object into a dict
structs_hub_spot_list_filter_dict = structs_hub_spot_list_filter_instance.to_dict()
# create an instance of StructsHubSpotListFilter from a dict
structs_hub_spot_list_filter_from_dict = StructsHubSpotListFilter.from_dict(structs_hub_spot_list_filter_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


