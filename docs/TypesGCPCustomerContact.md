# TypesGCPCustomerContact


## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**email** | **str** |  | [optional] 
**family_name** | **str** |  | [optional] 
**given_name** | **str** |  | [optional] 
**phone** | [**TypesPhoneNumber**](TypesPhoneNumber.md) |  | [optional] 

## Example

```python
from suger_sdk_python.models.types_gcp_customer_contact import TypesGCPCustomerContact

# TODO update the JSON string below
json = "{}"
# create an instance of TypesGCPCustomerContact from a JSON string
types_gcp_customer_contact_instance = TypesGCPCustomerContact.from_json(json)
# print the JSON string representation of the object
print(TypesGCPCustomerContact.to_json())

# convert the object into a dict
types_gcp_customer_contact_dict = types_gcp_customer_contact_instance.to_dict()
# create an instance of TypesGCPCustomerContact from a dict
types_gcp_customer_contact_from_dict = TypesGCPCustomerContact.from_dict(types_gcp_customer_contact_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


