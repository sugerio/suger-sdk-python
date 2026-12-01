# TypesGcpCosellAddress


## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**address_lines** | **List[str]** |  | [optional] 
**administrative_area** | **str** |  | [optional] 
**language_code** | **str** |  | [optional] 
**locality** | **str** |  | [optional] 
**organization** | **str** |  | [optional] 
**postal_code** | **str** |  | [optional] 
**recipients** | **List[str]** |  | [optional] 
**region_code** | **str** |  | [optional] 
**sorting_code** | **str** |  | [optional] 
**sublocality** | **str** |  | [optional] 

## Example

```python
from suger_sdk_python.models.types_gcp_cosell_address import TypesGcpCosellAddress

# TODO update the JSON string below
json = "{}"
# create an instance of TypesGcpCosellAddress from a JSON string
types_gcp_cosell_address_instance = TypesGcpCosellAddress.from_json(json)
# print the JSON string representation of the object
print(TypesGcpCosellAddress.to_json())

# convert the object into a dict
types_gcp_cosell_address_dict = types_gcp_cosell_address_instance.to_dict()
# create an instance of TypesGcpCosellAddress from a dict
types_gcp_cosell_address_from_dict = TypesGcpCosellAddress.from_dict(types_gcp_cosell_address_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


