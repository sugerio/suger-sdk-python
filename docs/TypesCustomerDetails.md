# TypesCustomerDetails


## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**address** | [**TypesGcpCosellAddress**](TypesGcpCosellAddress.md) |  | [optional] 
**domain** | **str** |  | [optional] 
**employee_count** | **int** |  | [optional] 
**industry** | **str** |  | [optional] 
**organization_name** | **str** |  | [optional] 

## Example

```python
from suger_sdk_python.models.types_customer_details import TypesCustomerDetails

# TODO update the JSON string below
json = "{}"
# create an instance of TypesCustomerDetails from a JSON string
types_customer_details_instance = TypesCustomerDetails.from_json(json)
# print the JSON string representation of the object
print(TypesCustomerDetails.to_json())

# convert the object into a dict
types_customer_details_dict = types_customer_details_instance.to_dict()
# create an instance of TypesCustomerDetails from a dict
types_customer_details_from_dict = TypesCustomerDetails.from_dict(types_customer_details_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


