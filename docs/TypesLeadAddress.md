# TypesLeadAddress


## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**city** | **str** |  | [optional] 
**country_code** | **str** |  | [optional] 
**postal_code** | **str** |  | [optional] 
**state_or_region** | **str** |  | [optional] 

## Example

```python
from suger_sdk_python.models.types_lead_address import TypesLeadAddress

# TODO update the JSON string below
json = "{}"
# create an instance of TypesLeadAddress from a JSON string
types_lead_address_instance = TypesLeadAddress.from_json(json)
# print the JSON string representation of the object
print(TypesLeadAddress.to_json())

# convert the object into a dict
types_lead_address_dict = types_lead_address_instance.to_dict()
# create an instance of TypesLeadAddress from a dict
types_lead_address_from_dict = TypesLeadAddress.from_dict(types_lead_address_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


