# TypesCustomerInfo


## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**contact** | [**TypesGCPCustomerContact**](TypesGCPCustomerContact.md) |  | [optional] 
**customer_details** | [**TypesCustomerDetails**](TypesCustomerDetails.md) |  | [optional] 
**region** | **str** |  | [optional] 

## Example

```python
from suger_sdk_python.models.types_customer_info import TypesCustomerInfo

# TODO update the JSON string below
json = "{}"
# create an instance of TypesCustomerInfo from a JSON string
types_customer_info_instance = TypesCustomerInfo.from_json(json)
# print the JSON string representation of the object
print(TypesCustomerInfo.to_json())

# convert the object into a dict
types_customer_info_dict = types_customer_info_instance.to_dict()
# create an instance of TypesCustomerInfo from a dict
types_customer_info_from_dict = TypesCustomerInfo.from_dict(types_customer_info_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


