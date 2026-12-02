# TypesPhoneNumber


## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**e164_number** | **str** |  | [optional] 
**extension** | **str** |  | [optional] 
**short_code** | [**TypesShortCode**](TypesShortCode.md) |  | [optional] 

## Example

```python
from suger_sdk_python.models.types_phone_number import TypesPhoneNumber

# TODO update the JSON string below
json = "{}"
# create an instance of TypesPhoneNumber from a JSON string
types_phone_number_instance = TypesPhoneNumber.from_json(json)
# print the JSON string representation of the object
print(TypesPhoneNumber.to_json())

# convert the object into a dict
types_phone_number_dict = types_phone_number_instance.to_dict()
# create an instance of TypesPhoneNumber from a dict
types_phone_number_from_dict = TypesPhoneNumber.from_dict(types_phone_number_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


