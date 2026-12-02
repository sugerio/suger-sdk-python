# TypesCustomerContact


## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**family_name** | **str** |  | [optional] 
**given_name** | **str** |  | [optional] 
**primary** | **bool** |  | [optional] 
**role** | **str** |  | [optional] 
**title** | **str** |  | [optional] 

## Example

```python
from suger_sdk_python.models.types_customer_contact import TypesCustomerContact

# TODO update the JSON string below
json = "{}"
# create an instance of TypesCustomerContact from a JSON string
types_customer_contact_instance = TypesCustomerContact.from_json(json)
# print the JSON string representation of the object
print(TypesCustomerContact.to_json())

# convert the object into a dict
types_customer_contact_dict = types_customer_contact_instance.to_dict()
# create an instance of TypesCustomerContact from a dict
types_customer_contact_from_dict = TypesCustomerContact.from_dict(types_customer_contact_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


