# SugerAddress


## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**city** | **str** |  | [optional] 
**country** | **str** |  | [optional] 
**postal_code** | **str** |  | [optional] 
**state** | **str** |  | [optional] 
**street** | **str** |  | [optional] 

## Example

```python
from suger_sdk_python.models.suger_address import SugerAddress

# TODO update the JSON string below
json = "{}"
# create an instance of SugerAddress from a JSON string
suger_address_instance = SugerAddress.from_json(json)
# print the JSON string representation of the object
print(SugerAddress.to_json())

# convert the object into a dict
suger_address_dict = suger_address_instance.to_dict()
# create an instance of SugerAddress from a dict
suger_address_from_dict = SugerAddress.from_dict(suger_address_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


